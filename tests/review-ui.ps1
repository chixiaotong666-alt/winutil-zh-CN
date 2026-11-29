$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$scriptText=[IO.File]::ReadAllText("$root\winutil-zh-CN.ps1")
$tokens=$null;$errors=$null
$ast=[System.Management.Automation.Language.Parser]::ParseFile("$root\winutil-zh-CN.ps1",[ref]$tokens,[ref]$errors)
if($errors.Count){throw ($errors|Out-String)}
Add-Type -AssemblyName PresentationFramework,PresentationCore,WindowsBase
$sync=@{configs=@{};preferences=@{};selectedApps=@();currentTab='Review';ImportInProgress=$true}
foreach($name in @('applications','appnavigation','themes','tweaks','feature','appx')) {
 $match=[regex]::Match($scriptText,'(?s)\$sync.configs\.'+$name+' = @''\r?\n(.*?)\r?\n''@')
 $sync.configs[$name]=$match.Groups[1].Value|ConvertFrom-Json
}
$sync.configs.applicationsHashtable=@{}
foreach($p in $sync.configs.applications.PSObject.Properties){$sync.configs.applicationsHashtable[$p.Name]=$p.Value}
$xaml=[regex]::Match($scriptText,'(?s)\$inputXML = @''\r?\n(.*?)\r?\n''@').Groups[1].Value
$reader=New-Object Xml.XmlNodeReader ([xml]$xaml)
$window=[Windows.Markup.XamlReader]::Load($reader)
$sync.Form=$window
foreach($name in @('Invoke-WinutilThemeChange','Invoke-WPFUIElements','Get-WinUtilEntryToolTip','New-WinUtilFossBadge','Get-WinUtilAppEntryHandlers','Initialize-InstallCategoryAppList','Initialize-InstallAppEntries','Find-AppsByNameOrDescription')) {
 $f=$ast.Find({param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -eq $name},$true)
 if(-not $f){throw "Missing UI function: $name"}
 Invoke-Expression $f.Extent.Text
}
# Only UI constructors run. State readers and action callbacks are deterministic test doubles.
function Get-WinUtilToggleStatus {return $false}
function Get-WinUtilRegistryComboState {return 'Enabled'}
function Set-WinUtilRegistryComboState {param($Registry,$State) $script:recordedState=$State}
function Invoke-WPFSelectedCheckboxesUpdate {}
function Invoke-WinUtilTweaks {throw 'System modification attempted during UI review'}
function Invoke-WPFButton {throw 'Action attempted during UI review'}
function Start-WinUtilInstallAppRendering {}
function Get-WinUtilAppIcon {New-Object Windows.Media.DrawingImage}
Invoke-WinutilThemeChange -theme Light
Invoke-WPFUIElements -configVariable $sync.configs.appnavigation -targetGridName appscategory -columncount 1
Invoke-WPFUIElements -configVariable $sync.configs.tweaks -targetGridName tweakspanel -columncount 2
Invoke-WPFUIElements -configVariable $sync.configs.feature -targetGridName featurespanel -columncount 2
Invoke-WPFUIElements -configVariable $sync.configs.appx -targetGridName appxpanel -columncount 2
$items=New-Object Windows.Controls.ItemsControl
$sync.ItemsControl=$items
Initialize-InstallCategoryAppList -TargetElement $items -Apps $sync.configs.applicationsHashtable
$rendered=0
while($sync.InstallAppRenderQueue.Count) {
 $batch=$sync.InstallAppRenderQueue.Dequeue()
 $checkboxes=@(Initialize-InstallAppEntries -TargetElement $batch.TargetElement -AppKeys $batch.AppKeys)
 foreach($cb in $checkboxes){$sync[$cb.Tag]=$cb;$rendered++}
}
if($rendered -ne $sync.configs.applicationsHashtable.Count){throw 'App rendering count mismatch'}
foreach($category in $items.Items) {
 foreach($entry in $category.Children[1].Children) {
  if([string]$entry.ToolTip -notmatch '[\u4e00-\u9fff]'){throw "English app tooltip: $($entry.Tag)"}
  if([string]$entry.ToolTip -match 'Preset key:|上游原文'){throw "English tooltip suffix: $($entry.Tag)"}
 }
}
# Exercise the real selection event; the writer is a recording test double.
$mpo=$sync.WPFMultiplaneOverlay
if($mpo.SelectedItem.Tag -ne 'Enabled' -or $mpo.SelectedItem.Content -ne '启用'){throw 'Initial MPO selection mismatch'}
$mpo.SelectedIndex=1
if($script:recordedState -ne 'Disabled (Compatibility)'){throw 'MPO compatibility state mismatch'}
$mpo.SelectedIndex=2
if($script:recordedState -ne 'Fully Disabled'){throw 'MPO full-disable state mismatch'}
foreach($option in $mpo.Items){if([string]$option.ToolTip -notmatch '[\u4e00-\u9fff]'){throw 'Untranslated MPO tooltip'}}
$dns=$sync.WPFchangedns
if($dns.SelectedItem.Tag -ne 'Default' -or $dns.SelectedItem.Content -ne '默认'){throw 'Default DNS mapping mismatch'}
$dns.SelectedIndex=2
if($dns.SelectedItem.Tag -ne 'Fastest' -or $dns.SelectedItem.Content -ne '测速选择最快'){throw 'Fastest DNS mapping mismatch'}
# Filter uses original categories even though category labels are Chinese.
Find-AppsByNameOrDescription -SearchString '' -Categories @('Multimedia Tools')
$visible=@($items.Items|Where-Object {$_.Visibility -eq 'Visible'})
if($visible.Count -ne 1 -or $visible[0].Children[0].Content -ne '- 多媒体工具'){throw 'Category filtering failed'}
Find-AppsByNameOrDescription -SearchString '硬件信息' -Categories @()
$cpu=$sync.WPFInstallcpuz.Parent.Parent
if($cpu.Visibility -ne 'Visible'){throw 'Chinese description search failed'}
Find-AppsByNameOrDescription -SearchString '' -Categories @()
function Save-Preview($element,$path,$width=1500,$height=900) {
 $element.Measure([Windows.Size]::new($width,$height));$element.Arrange([Windows.Rect]::new(0,0,$width,$height));$element.UpdateLayout()
 $bitmap=[Windows.Media.Imaging.RenderTargetBitmap]::new($width,$height,96,96,[Windows.Media.PixelFormats]::Pbgra32)
 $bitmap.Render($element)
 $encoder=[Windows.Media.Imaging.PngBitmapEncoder]::new();$encoder.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create($bitmap))
 $stream=[IO.File]::Create($path);try{$encoder.Save($stream)}finally{$stream.Dispose()}
}
$preview=[Windows.Controls.StackPanel]::new();$preview.Background=[Windows.Media.Brushes]::White
$title=[Windows.Controls.TextBlock]::new();$title.Text='CPU-Z 悬浮说明（从实际软件卡片读取）';$title.FontSize=20;$title.Margin='20';$title.FontFamily='Microsoft YaHei UI';$preview.Children.Add($title)|Out-Null
$tip=[Windows.Controls.TextBlock]::new();$tip.Text=[string]$cpu.ToolTip;$tip.FontSize=16;$tip.Margin='20';$tip.TextWrapping='Wrap';$tip.FontFamily='Microsoft YaHei UI';$preview.Children.Add($tip)|Out-Null
Save-Preview $preview "$root\docs\tooltip-cpuz.png" 720 230
$window.FindName('WPFTabNav').SelectedIndex=0
$appGrid=$window.FindName('appspanel');$appGrid.Children.Clear();$appGrid.Children.Add($items)|Out-Null
# Render the actual app page content offscreen, without launching the utility.
Save-Preview $window.Content "$root\docs\apps-preview.png" 1500 900
$result="PASS: $rendered app cards and Chinese tooltips; all four generated config panels; MPO selection and DNS mappings; category filtering and Chinese search; offscreen previews"
$result
$window.Close()
