$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$path = Join-Path $root 'winutil-zh-CN.ps1'
$s = [IO.File]::ReadAllText($path)
$original = [IO.File]::ReadAllText((Join-Path $root 'upstream\winutil.ps1'))
$tok = $null; $err = $null
[System.Management.Automation.Language.Parser]::ParseFile($path,[ref]$tok,[ref]$err) | Out-Null
if ($err.Count) { throw ($err | Out-String) }
Add-Type -AssemblyName PresentationFramework, PresentationCore, WindowsBase
$pattern = '(?s)\$inputXML = @''\r?\n(.*?)\r?\n''@'
$xaml = [regex]::Match($s,$pattern).Groups[1].Value
$reader = New-Object System.Xml.XmlNodeReader ([xml]$xaml)
$window = [Windows.Markup.XamlReader]::Load($reader)
$expected = @('Install','Tweaks','Config','Updates','Win11ISO','AppX')
for ($i=1; $i -le 6; $i++) {
 $tab=$window.FindName("WPFTab$i")
 if ($tab.Header -ne $expected[$i-1]) { throw "Tab routing mismatch: $i" }
}
foreach ($name in @('applications','appnavigation','tweaks','feature','appx')) {
 $p='(?s)\$sync.configs\.'+$name+' = @''\r?\n(.*?)\r?\n''@'
 $a=[regex]::Match($original,$p).Groups[1].Value | ConvertFrom-Json
 $b=[regex]::Match($s,$p).Groups[1].Value | ConvertFrom-Json
 foreach ($prop in $a.PSObject.Properties) {
  if ($a.($prop.Name).Category -ne $b.($prop.Name).Category) { throw "Category mismatch: $($prop.Name)" }
 }
}
'PASS: PowerShell 5.1 syntax; actual WPF XAML load; all 6 tab routing identifiers; application/tweak category identifiers'
# Evaluate the actual display-assignment statements without running application actions.
$ast = [System.Management.Automation.Language.Parser]::ParseFile($path,[ref]$tok,[ref]$err)
$init = $ast.Find({param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -eq 'Initialize-InstallCategoryAppList'},$true)
$assignments = @($init.FindAll({param($n) $n -is [System.Management.Automation.Language.AssignmentStatementAst] -and $n.Left.Extent.Text -in @('$categoryDisplayNames','$categoryDisplayName','$toggleButton.Content')},$true))
foreach ($pair in @(@('Multimedia Tools','多媒体工具'),@('Utilities','实用工具'),@('Browsers','浏览器'))) {
 $Category=$pair[0]
 $toggleButton=New-Object Windows.Controls.Label
 foreach ($assignment in $assignments) { Invoke-Expression $assignment.Extent.Text }
 if ($toggleButton.Content -ne ('- '+$pair[1])) { throw "Dynamic category label mismatch: $Category" }
}
foreach ($pair in @(@('Actions','操作'),@('Package Manager','软件包管理器'),@('Selection','选择'))) {
 if ($categoryDisplayNames[$pair[0]] -ne $pair[1]) { throw "Sidebar label mismatch: $($pair[0])" }
}
$sync=@{WPFselectedAppsButton=(New-Object Windows.Controls.Button);selectedApps=@('one','two')}
$count=2
$counts=@($ast.FindAll({param($n) $n -is [System.Management.Automation.Language.AssignmentStatementAst] -and $n.Left.Extent.Text -eq '$sync.WPFselectedAppsButton.Content'},$true))
foreach ($assignment in $counts) {
 Invoke-Expression $assignment.Extent.Text
 if ($sync.WPFselectedAppsButton.Content -ne '已选软件：2') { throw 'Dynamic selected-app count mismatch' }
}
if ($xaml -match 'Note: Hover over items|Recommended selections are for normal users') { throw 'Untranslated tweak notice' }
'PASS: generated category/sidebar display names; both dynamic count updates; translated tweak notice'
$window.Close()
