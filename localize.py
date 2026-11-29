import re,json,pathlib,html
import sys
sys.stdout.reconfigure(encoding='utf-8')
root=pathlib.Path(__file__).resolve().parent
s=root.joinpath('upstream/winutil.ps1').read_text(encoding='utf-8-sig')
translations={}
def add(lines):
 for line in lines.strip().splitlines():
  a,b=line.split('|',1);translations[a]=b
add('''Install|软件安装
Tweaks|系统调整
Config|系统配置
Updates|更新管理
Win11 Creator|Win11 镜像制作
Win11ISO|Win11 镜像制作
Cut|剪切
Copy|复制
Paste|粘贴
All|全部
Browsers|浏览器
Communications|通讯软件
Development|开发工具
Document|文档工具
Games|游戏
Microsoft Tools|微软工具
Multimedia Tools|多媒体工具
Pro Tools|专业工具
Selfhosted Tools|自托管工具
Utilities|实用工具
Actions|操作
Package Manager|软件包管理器
Selection|选择
Install/Upgrade Applications|安装／升级所选软件
Uninstall Applications|卸载所选软件
Upgrade all Applications|升级全部软件
Collapse All Categories|折叠全部分类
Expand All Categories|展开全部分类
Clear Selection|清空选择
Show Installed Apps|显示已安装软件
Selected Apps: 0|已选软件：0
Free and Open Source Software|自由及开源软件
Auto|自动
Dark|深色
Light|浅色
Reset|重置
Apply|应用
Settings|设置
Import|导入
Export|导出
Export Environment Report|导出环境报告
About|关于
Documentation|使用文档
Sponsors|赞助者
Minimize|最小化
Close|关闭
Font Scaling|字体缩放
Small|小
Large|大
Change the WinUtil UI Theme|更改界面主题
Follow the Windows Theme|跟随 Windows 主题
Use Dark Theme|使用深色主题
Use Light Theme|使用浅色主题
Adjust Font Scaling for Accessibility|调整字体大小
Import Configuration from exported file.|从已导出的文件导入配置。
Export Selected Elements and copy execution command to clipboard.|导出所选项目，并复制执行命令到剪贴板。
Export a read-only diagnostics report for troubleshooting.|导出只读诊断报告，便于排查问题。
Press Ctrl-F and type app name to filter application list below. Press Esc to reset the filter|按 Ctrl+F 输入软件名称进行筛选；按 Esc 清除筛选
Running and queued operations|正在执行及排队中的操作
Filter by category. Ctrl click to select more than one.|按分类筛选；按住 Ctrl 可多选。
Installing...|正在安装……
This can take several minutes. Progress is shown below.|可能需要几分钟，下方显示执行进度。
Recommended Selections:|推荐方案：
 Standard | 标准 
 Minimal | 精简 
 Advanced | 高级 
 Clear | 清空 
 Select Installed Tweaks | 选择已应用的调整 
 AppX Removal | 移除预装应用 
Run Tweaks|执行所选调整
Undo Selected Tweaks|撤销所选调整
Applying tweaks...|正在应用调整……
Windows Update Profiles|Windows 更新策略
Choose how Windows receives updates. Each profile replaces the Windows Update settings managed by WinUtil.|选择 Windows 获取更新的方式。每个方案会替换 WinUtil 管理的更新设置。
Recommended|推荐方案
Balanced security and stability|兼顾安全与稳定
- Defers feature updates for 365 days|- 功能更新延迟 365 天
- Defers quality updates for 4 days|- 质量更新延迟 4 天
- Excludes drivers from quality updates|- 质量更新不包含驱动程序
- Notifies when downloaded updates are ready to install|- 已下载的更新可安装时通知
Available on Windows Pro, Enterprise, and Education editions.|适用于 Windows 专业版、企业版和教育版。
Apply Recommended|应用推荐方案
Windows Default|Windows 默认
Return control to Windows|由 Windows 管理更新
- Removes Windows Update policies applied by WinUtil|- 移除 WinUtil 应用的更新策略
- Restores update service startup settings|- 恢复更新服务启动设置
- Re-enables update scheduled tasks|- 重新启用更新计划任务
Use this to undo the Recommended or Disable profile.|用于撤销推荐方案或禁用更新方案。
Restore Defaults|恢复默认设置
Disable Updates|禁用更新
Advanced use only|仅供高级用途
- Disables automatic update policy|- 禁用自动更新策略
- Stops update services and scheduled tasks|- 停止更新服务和计划任务
- Clears downloaded update files|- 清除已下载的更新文件
Security updates will not be installed while this profile is active.|启用此方案期间，系统也不会安装安全更新。
Changes apply system-wide. Restart Windows after switching profiles. Use Restore Defaults to undo WinUtil update policies.|设置影响整个系统。切换后请重启 Windows；点击“恢复默认设置”可撤销 WinUtil 更新策略。
Back to the previous step|返回上一步
Forward to the next step|前往下一步
1   Select ISO|1   选择 ISO
Select your Windows 11 ISO|选择 Windows 11 ISO 镜像
ISO file|ISO 文件
No ISO selected...|尚未选择 ISO……
Browse|浏览
File size:|文件大小：
Mount &amp; Verify ISO|挂载并验证 ISO
 You must use an official Microsoft ISO| 请使用微软官方 ISO 镜像
Open Microsoft Download Page|打开微软下载页面
2   Modify Image|2   修改镜像
Modify the image|修改镜像
Mounted at|挂载位置
Image file|镜像文件
Windows edition|Windows 版本
Inject current system drivers|注入当前系统驱动
Injects boot-storage drivers for Setup and adds exported drivers to the selected install.wim edition individually, skipping incompatible packages.|为安装环境注入启动存储驱动，并逐个将导出的驱动加入所选 install.wim 版本，跳过不兼容的包。
Run Windows ISO Modification and Creator|开始修改并制作 Windows 镜像
What this does to the image|将对镜像进行以下修改
Removes the preinstalled apps and the OneDrive setup|移除预装应用和 OneDrive 安装程序
Bypasses the TPM, Secure Boot, CPU, RAM and storage checks|跳过 TPM、安全启动、CPU、内存和存储要求检查
Skips the Microsoft account screen so you can use a local account|跳过微软账户页面，使用本地账户
Turns off telemetry, Copilot, the chat icon and search box suggestions|关闭遥测、Copilot、聊天图标及搜索框建议
Pins the edition you picked above so Setup does not choose another one|固定上方所选版本，避免安装程序选择其他版本
3   Output|3   输出
Your image is ready|镜像已准备就绪
Save as an ISO File|另存为 ISO 文件
Write Directly to a USB Drive (ERASES DRIVE)|直接写入 U 盘（会清空该盘）
USB drive|U 盘
Refresh|刷新
Erase &amp; Write to USB|清空并写入 U 盘
Done with this image? Clear the temporary files and start again from step 1.|制作完成后，可清理临时文件并从第一步重新开始。
Start Over|重新开始
Delete the temporary working directory and go back to the first step|删除临时工作目录并返回第一步
Working...|正在处理……
This can take several minutes. Progress is written to the status log.|可能需要几分钟，进度会写入状态日志。
Status Log|状态日志
Ready. Please select a Windows 11 ISO to begin.|准备就绪。请选择 Windows 11 ISO 镜像。
Selections:|选择方案：
 Default | 默认 
 Select Installed | 选择已安装项 
 Select All | 全选 
 Clear Selection | 清空选择 
Back to Tweaks|返回系统调整
Install Selected|安装所选项
Remove Selected|移除所选项
Install Features|安装所选功能
AutoLogon - Run|运行自动登录工具
Windows Update - Reset|重置 Windows 更新
Network - Reset|重置网络
System Corruption Scan - Run|扫描并修复系统文件
WinGet - Reinstall|重新安装 WinGet
Computer Management|计算机管理
Control Panel|控制面板
Mouse Properties|鼠标属性
Network Connections|网络连接
Power Panel|电源选项
Printer Panel|打印机设置
Programs and Features|程序和功能
Region|区域
Security and Maintenance|安全和维护
Sound Settings|声音设置
System Properties|系统属性
Time and Date|日期和时间
Windows Defender Firewall|Windows Defender 防火墙
Windows Restore|系统还原
CTT PowerShell Profile - Install|安装 CTT PowerShell 配置
CTT PowerShell Profile - Remove|移除 CTT PowerShell 配置
OpenSSH Server - Enable|启用 OpenSSH 服务器
DNS - Set to:|DNS 设置为：
Ultimate Performance Profile - Enable|启用卓越性能电源计划
Ultimate Performance Profile - Disable|移除卓越性能电源计划''')
add('''.NET Framework (Versions 2, 3, 4) - Enable|启用 .NET Framework（2、3、4）
NTP Server - Enable|启用 NTP 时间同步服务器
Hyper-V - Enable|启用 Hyper-V 虚拟化
Legacy Media Components (WMP, DirectPlay) - Enable|启用旧版媒体组件（WMP、DirectPlay）
Windows Subsystem for Linux (WSL) - Enable|启用 Linux 子系统（WSL）
Network File System (NFS) - Enable|启用网络文件系统（NFS）
Registry Backup (Daily Task 12:30am) - Enable|启用注册表每日备份（凌晨 00:30）
Legacy F8 Boot Recovery - Enable|启用传统 F8 启动恢复菜单
Legacy F8 Boot Recovery - Disable|禁用传统 F8 启动恢复菜单
Windows Sandbox - Enable|启用 Windows 沙盒
Feedback Hub|反馈中心
Get Help|获取帮助
Media Player|媒体播放器
Bing Search|必应搜索
Quick Assist|快速助手
Dev Home|开发者主页
Mobile Devices|移动设备
To Do|微软待办
Phone Link|手机连接
Sticky Notes|便笺
Sound Recorder|录音机
Clock|时钟
Paint|画图
Notepad|记事本
Snipping Tool|截图工具
Calculator|计算器
Camera|相机
Photos|照片
News|资讯
Weather|天气
Xbox App|Xbox 应用
Xbox Game Bar|Xbox 游戏栏
Xbox Identity Provider|Xbox 身份验证组件
Xbox Speech To Text Overlay|Xbox 语音转文字组件
Xbox TCUI|Xbox 登录界面组件
Start Experiences App|开始体验应用（小组件）
Solitaire Collection|微软纸牌合集
Movies & TV|电影和电视''')
tweak_names='''活动历史|休眠|任务栏小组件|旧版开始菜单布局|微软商店搜索推荐|位置跟踪|服务启动方式|svchost.exe 服务拆分|Brave 浏览器精简|未签名 RDP 文件警告|Edge 浏览器精简|消费者功能与应用推荐|遥测|传递优化|Microsoft Edge|BitLocker|硬件时钟使用 UTC|Microsoft OneDrive|资源管理器主页与图库|视觉效果设为最佳性能|禁用预留存储|创建系统还原点|任务栏右键结束任务|存储感知|Windows AI 功能|Windows 平台二进制表（WPBT）|阻止设备配套应用|Razer 软件自动安装|罗技下载助手自动安装|通知区域与日历|Adobe 网络地址阻止列表|经典右键菜单|运行磁盘清理|删除临时文件|优先使用 IPv4|Teredo 隧道|Windows 搜索索引|IPv6|商店应用后台运行|资源管理器自动识别文件夹类型|蓝屏详细信息|任务栏电池百分比|Windows 深色主题|显示文件扩展名|显示隐藏文件|登录与关机详细信息|新版 Outlook|始终显示滚动条|多平面叠加（MPO）|鼠标加速|开机启用数字锁定|窗口贴靠|S0 睡眠期间联网|S3 睡眠|设置应用主页|开始菜单必应搜索|登录背景模糊|禁用锁屏|开始菜单推荐|粘滞键|任务栏图标居中|任务栏搜索图标|任务视图图标|游戏模式|启用长路径|运行 O&O ShutUp10++'''.split('|')
descs='''停止发布或上传用户活动，保留剪贴板历史。
关闭休眠功能；休眠会在关机前保存内存内容。
移除任务栏上的小组件。
恢复 25H2 新布局之前的开始菜单；较新 Windows 版本可能不生效，请核对原说明。
不在开始菜单搜索中显示微软商店推荐应用。
关闭位置跟踪。
将部分服务的启动方式改为手动。
关闭服务宿主拆分以减少 svchost.exe 进程及内存开销；可能影响服务隔离。
关闭 Brave Rewards、Leo AI、加密钱包和 VPN 等功能。
关闭启动未签名 RDP 文件时的警告。
关闭 Edge 中的部分遥测、弹窗及干扰功能。
阻止推广应用自动安装，减少微软商店应用推荐。
关闭微软遥测。
停止向互联网或局域网其他电脑上传更新，减少上传带宽占用。
通过上游脚本的处理流程卸载 Edge。
禁用 BitLocker 磁盘加密。
将硬件时钟设为 UTC，适用于 Windows/Linux 双系统时间同步。
卸载 OneDrive；上游流程会临时保护用户文件，但操作前仍需核对同步状态。
移除资源管理器的主页和图库，并默认打开“此电脑”。
将系统视觉效果设置为最佳性能。
关闭 Windows 为更新和临时文件保留的存储空间；大版本更新前建议恢复。
执行调整时创建系统还原点，以便需要时恢复。
在任务栏程序右键菜单中启用“结束任务”。
关闭自动清理临时文件的存储感知功能。
移除并禁用 Windows AI 相关功能及软件包。
阻止设备厂商利用 WPBT 在系统启动时运行配套程序。
阻止连接设备时自动下载配套软件；可能影响部分设备功能。
阻止 Razer 软件自动安装。
阻止 Windows 更新自动重新安装罗技下载助手。
关闭系统通知及日历。
阻止访问部分 Adobe 激活和遥测服务器，可能影响相关服务。
恢复资源管理器中的经典右键菜单。
清理 C 盘及旧 Windows 更新文件。
清空 TEMP 临时文件夹。
优先使用 IPv4；实际效果取决于网络环境。
关闭 Teredo IPv6 隧道，可能影响部分游戏联网。
停止并禁用 Windows Search 索引服务；减少后台磁盘活动，但影响索引搜索。
禁用 IPv6。
禁止微软商店应用在后台运行。
禁用资源管理器根据内容自动判断文件夹类型，可能改善浏览速度。
蓝屏时显示更多诊断信息。
在系统托盘电池图标旁显示电量百分比。
切换系统和应用的深色主题。
在资源管理器中显示 .exe、.png 等文件扩展名。
在资源管理器中显示隐藏文件。
在系统启动、登录和关机期间显示详细消息。
切换使用新版 Outlook。
开启后始终显示滚动条，关闭后空闲时自动隐藏。
切换多平面叠加；可能影响显示兼容性和图形性能。
切换指针移动随鼠标移动速度变化的加速效果。
控制启动时数字锁定键的状态。
切换拖动窗口时的贴靠功能。
控制现代待机（S0）期间的网络连接。
切换现代待机与 S3 睡眠；是否支持取决于设备硬件及固件。
切换 Windows 设置应用的主页。
切换 Windows 搜索中的必应网络搜索结果。
切换登录背景的亚克力模糊效果。
开机或唤醒时跳过锁屏，直接显示登录界面。
切换开始菜单推荐区域；禁用也可能关闭锁屏的 Windows 聚焦。
切换连续按 Shift 时触发的粘滞键功能。
切换任务栏图标左对齐或居中。
显示或隐藏任务栏搜索按钮。
显示或隐藏任务视图按钮。
控制 Windows 是否优先为游戏分配系统资源。
启用超过 260 个字符的文件路径支持。
下载并运行 O&O ShutUp10++；需要联网，文件来自 oo-software.com。'''.splitlines()
assert len(tweak_names)==len(descs),(len(tweak_names),len(descs))
add('''Bing & Web Services|必应与网络服务
Customize Preferences|个性化设置
Developer Tools|开发者工具
Essential Tweaks|基础调整
Features|可选功能
Fixes|修复工具
Legacy Windows Panels|传统 Windows 设置面板
Microsoft Apps|微软应用
Microsoft Ecosystem|微软生态服务
Performance Plans - NOT FOR LAPTOPS|性能电源计划（不适用于笔记本）
Powershell Profile Powershell 7+ Only|PowerShell 配置（仅限 PowerShell 7 及以上）
Remote Access|远程访问
Utilities & Productivity|实用与效率工具
Xbox & Gaming|Xbox 与游戏
Advanced Tweaks - CAUTION|高级调整（谨慎操作）
Install or upgrade the selected applications|安装或升级所选软件
Uninstall the selected applications|卸载所选软件
Upgrade all applications to the latest version|将全部软件升级到最新版本
Show installed applications|显示已安装软件
Show the selected applications|查看已选软件
AIMP (Music Player)|AIMP（音乐播放器）
foobar2000 (Music Player)|foobar2000（音乐播放器）
Blender (3D Graphics)|Blender（三维图形）
GIMP (Image Editor)|GIMP（图像编辑器）
ShareX (Screenshots)|ShareX（屏幕截图）
VLC (Video Player)|VLC（视频播放器）
EarTrumpet (Audio)|EarTrumpet（音量控制）
ImageGlass (Image Viewer)|ImageGlass（图片查看器）''')
original_configs={m[1]:json.loads(m[2]) for m in re.finditer(r"\$sync.configs\.(\w+) = @'\n(.*?)\n'@ \| ConvertFrom-Json",s,re.S)}
add('''ChatGPT Desktop|ChatGPT 桌面版
Claude Desktop|Claude 桌面版
WhatsApp Desktop|WhatsApp 桌面版
NAPS2 (Scanner)|NAPS2（文档扫描）
Oh My Posh (Prompt)|Oh My Posh（命令提示符）
Starship (Shell Prompt)|Starship（命令提示符）
Syncthing (CLI / Web UI)|Syncthing（命令行／网页界面）
Moonlight/GameStream Client|Moonlight／GameStream 客户端
Sunshine/GameStream Server|Sunshine／GameStream 服务器
Jellyfin Media Player|Jellyfin 媒体播放器
Jellyfin Server|Jellyfin 服务器
Kodi Media Center|Kodi 媒体中心
Plex Media Server|Plex 媒体服务器
Plex Desktop|Plex 桌面版
Nextcloud Desktop|Nextcloud 桌面版
ONLYOFFICE Desktop|ONLYOFFICE 桌面版''')
app_descriptions=dict(line.split('|',1) for line in root.joinpath('app-descriptions-zh.txt').read_text(encoding='utf-8-sig').splitlines() if line)
assert set(app_descriptions)=={k.removeprefix('WPFInstall') for k in original_configs['applications']}, 'Application translation coverage mismatch'
for key,entry in original_configs['applications'].items():
 translations[entry['description']]=app_descriptions[key.removeprefix('WPFInstall')]
for line in root.joinpath('config-descriptions-zh.txt').read_text(encoding='utf-8-sig').splitlines():
 if line:
  config,key,translated=line.split('|',2)
  translations[original_configs[config][key]['Description']]=translated
count=[0]
tweak_description_overrides={
 'WPFTweaksSvcHostSplitting':'禁用服务宿主拆分，减少 svchost.exe 进程和内存开销。上游建议用于内存不超过 12 GB 的低性能系统；可能影响 Xbox 服务。更改后需要重启 Windows。',
 'WPFTweaksHiber':'关闭休眠功能。休眠会在关机前将内存内容保存到磁盘，主要用于笔记本电脑。',
 'WPFTweaksRemoveEdge':'通过在旧版 Edge 目录创建占位 MicrosoftEdge.exe 文件，让 Windows 解锁官方卸载程序，从系统层面卸载 Edge。',
 'WPFTweaksRemoveOneDrive':'先禁止删除 OneDrive 用户文件，再调用其卸载程序卸载，最后恢复原有权限。',
 'WPFTweaksReservedStorage':'禁用 Windows 为更新和临时文件保留的约 7–10 GB 存储空间。仅建议小容量磁盘使用；大版本更新前应重新启用，避免安装失败。',
 'WPFTweaksWPBT':'禁用 Windows 平台二进制表（WPBT）。启用时，设备厂商可在开机时运行防盗软件、驱动等程序，也可能未经用户同意强制安装软件，存在潜在安全风险。',
 'WPFTweaksPreventDeviceMetadataFromNetwork':'阻止连接设备时自动安装附加软件，例如插入显示器时出现的推广程序。此类自动安装可能带来安全风险。',
 'WPFTweaksBlockAdobeNet':'选择性阻止连接 Adobe 激活和遥测服务器，减少干扰；可能影响相关服务。原方案贡献者：Ruddernation-Designs。',
 'WPFTweaksRazerBlock':'阻止所有 Razer 软件安装。上游说明：硬件无需此软件也能工作。',
 'WPFTweaksLogiBlock':'阻止 Windows 更新随罗技驱动反复安装罗技下载助手。上游说明：罗技硬件无需此助手也能工作。',
 'WPFTweaksDisableSearchIndexing':'停止并禁用 Windows Search（WSearch）索引服务，减少后台磁盘活动，主要适用于机械硬盘。警告：资源管理器和开始菜单中的文件搜索会明显变慢，因为系统不再维护索引。撤销后恢复并启动此服务。',
 'WPFTweaksDisableExplorerAutoDiscovery':'禁用资源管理器根据文件夹内容自动判断类型，可能改善浏览速度。警告：这也会禁用资源管理器中的分组功能。',
 'WPFTweaksTeredo':'禁用 Teredo IPv6 网络隧道。该功能可能增加延迟，但禁用后也可能影响某些游戏联网。',
 'WPFMultiplaneOverlay':'多平面叠加（MPO）用于合成多个图像层，某些显卡可能出现兼容性问题。此设置更改后立即生效。',
 'WPFToggleStartMenuRecommendations':'切换开始菜单推荐区域。警告：禁用后也可能连带关闭锁屏上的 Windows 聚焦功能。',
 'WPFOOSUbutton':'每次点击都会从 oo-software.com 下载约 82 MB 的 O&O ShutUp10++ 并运行。不安装到系统，文件保存在 %LocalAppData%\\winutil。'
}
def config_replace(m):
 name=m.group(1);raw=m.group(2);d=json.loads(raw)
 if name=='tweaks':
  entries=list(d.values())
  assert len(entries)==len(tweak_names)+3
  for v,title,desc in zip(entries,tweak_names,descs):
   old=v['Content'];suffix=''
   for en,cn in [(' - Disable And Remove',' — 禁用并移除'),(' - Disable',' — 禁用'),(' - Enable',' — 启用'),(' - Set to Manual',' — 设为手动'),(' - Remove',' — 移除')]:
    if old.endswith(en):suffix=cn;break
   v['Content']=title+suffix if not any(x in title for x in ['禁用','移除','创建','运行','删除','设为']) else title
   v['Description']=desc;count[0]+=2
  for key,desc in tweak_description_overrides.items():d[key]['Description']=desc
 def walk(o):
  if isinstance(o,dict):
   for k,v in o.items():
    if k in ['Content','Description','category','Category','Header','Title'] and isinstance(v,str) and v in translations:o[k]=translations[v];count[0]+=1
    elif isinstance(v,(dict,list)):walk(v)
  elif isinstance(o,list):
   for v in o:walk(v)
 walk(d)
 # Keep all executable and identifier fields exactly as before; only replace visible JSON string values.
 def field(f):
  key=f.group(1);value=json.loads(f.group(2));new=value
  def find(o):
   pass
  if value in translations:new=translations[value]
  if name=='tweaks':
   for orig,val in zip(json.loads(raw).values(),d.values()):
    if key in ['Content','Description'] and orig.get(key)==value:new=val.get(key,value);break
  return '"'+key+'": '+json.dumps(new,ensure_ascii=False)
 raw=re.sub(r'"(Content|Description|content|description|Header|Title)"\s*:\s*("(?:\\.|[^"\\])*")',field,raw)
 if name=='tweaks':
  combo_tips={"Uses Windows' default overlay behavior.":'使用 Windows 默认的叠加行为。',
   'Disables MPO using OverlayTestMode=5, the less aggressive compatibility method.':'使用 OverlayTestMode=5 禁用 MPO，属于改动较小的兼容方式。',
   'Disables MPO using OverlayTestMode=5 and DisableOverlays=1, the more aggressive method.':'同时设置 OverlayTestMode=5 和 DisableOverlays=1 来禁用 MPO，属于改动更大的方式。'}
  for en,cn in combo_tips.items():raw=raw.replace(json.dumps(en),json.dumps(cn,ensure_ascii=False))
 return '$sync.configs.'+name+" = @'\n"+raw+"\n'@ | ConvertFrom-Json"
s=re.sub(r"\$sync.configs\.(\w+) = @'\n(.*?)\n'@ \| ConvertFrom-Json",config_replace,s,flags=re.S)
a=s.index("$inputXML = @'");b=s.index("\n'@",a)
x=s[a:b]
text_nodes={
 'Choose an official Windows 11 ISO downloaded from Microsoft. It will be mounted and checked before anything is changed.':'请选择从微软下载的官方 Windows 11 ISO 镜像。程序会先挂载并验证镜像，再进行修改。',
 'Third-party, pre-modified, or unofficial images are not supported and may produce broken results. This is only meant for fresh and new Windows installs.':'不支持第三方、预先修改或非官方镜像，否则制作结果可能无法正常使用。此功能仅用于全新安装 Windows。',
 'On the download page choose Windows 11, your language, and 64-bit (x64).':'请在下载页面选择 Windows 11、所需语言以及 64 位（x64）版本。',
 'Pick what goes into the image, then start. This takes several minutes depending on your hardware.':'选择要加入镜像的内容，然后开始制作。根据硬件性能，处理可能需要几分钟。',
 'Save the modified image as an ISO file, or write it straight to a USB drive you can boot from.':'将修改后的镜像保存为 ISO 文件，或直接写入 U 盘以制作启动盘。',
 '!! All data on the selected USB drive will be permanently erased !!':'警告：所选 U 盘上的所有数据都将被永久清除！',
 'Note: Select the Windows AppX packages you wish to install or remove.':'提示：请选择要安装或移除的 Windows 预装应用包。',
 "'Install Selected' registers a local manifest for the current user when available, then falls back to the Microsoft Store.":'“安装所选项”会优先为当前用户注册本地应用清单；没有本地清单时，改用微软商店安装。',
 "'Remove Selected' removes packages for all users and stops new profiles from getting them by default.":'“移除所选项”会为所有用户移除应用包，并阻止新用户默认获得这些应用。'
}
for en,cn in text_nodes.items():
 pattern=r'\s+'.join(re.escape(word) for word in en.split())
 x,n=re.subn(pattern,lambda m:html.escape(cn),x)
 assert n==1,(en,n)
def attr(m):
 old=m.group(2)
 if old in translations:count[0]+=1;return m.group(1)+'="'+html.escape(translations[old],quote=True)+'"'
 if 'Offline Mode - No Internet Connection' in old:return m.group(1)+'="&#x26A0; 离线模式：未连接互联网"'
 return m.group(0)
x=re.sub(r'(Content|Text|Header|ToolTip|AutomationProperties.Name)="([^"]*)"',attr,x)
# Hidden tab headers are internal routing keys, not visible labels.
for key in ['Install','Tweaks','Config','Updates','Win11ISO','AppX']:
 x=re.sub(r'(<TabItem Header=)"[^"\n]*"( Visibility="Collapsed" Name="WPFTab[1-6]")',lambda m:m.group(0),x)
for index,key in enumerate(['Install','Tweaks','Config','Updates','Win11ISO','AppX'],1):
 x=re.sub(r'(<TabItem Header=)"[^"]*"( Visibility="Collapsed" Name="WPFTab'+str(index)+r'")',lambda m:m.group(1)+'"'+key+'"'+m.group(2),x)
for en,cn in {'<Underline>I</Underline>nstall':'软件安装 (I)','<Underline>T</Underline>weaks':'系统调整 (T)','<Underline>C</Underline>onfig':'系统配置 (C)','<Underline>U</Underline>pdates':'更新管理 (U)','<Underline>W</Underline>in11 Creator':'镜像制作 (W)'}.items():
 x=x.replace(en,cn)
s=s[:a]+x+s[b:]
# Translate display values at their creation sites; category keys remain English.
display_map='@{'+ '; '.join("'"+en.replace("'","''")+"'='"+cn.replace("'","''")+"'" for en,cn in translations.items()) +'}'
old='$toggleButton.Content = "- $Category"'
new='$categoryDisplayNames = '+display_map+'\n            $categoryDisplayName = if ($categoryDisplayNames.ContainsKey($Category)) { $categoryDisplayNames[$Category] } else { $Category }\n            $toggleButton.Content = "- $categoryDisplayName"'
assert s.count(old)==1
s=s.replace(old,new)
old='$label.Content = $categoryCleanName'
new='$categoryDisplayNames = '+display_map+'\n            if ($categoryDisplayNames.ContainsKey($categoryCleanName)) { $categoryCleanName = $categoryDisplayNames[$categoryCleanName] }\n            $label.Content = $categoryCleanName'
assert s.count(old)==1
s=s.replace(old,new)
assert s.count('"Selected Apps: $')==2
s=s.replace('"Selected Apps: $','"已选软件：$')
s=s.replace('Note: Hover over items to get a better description. Please be careful as many of these tweaks will heavily modify your system.', '提示：将鼠标悬停在项目上可查看详细说明。许多调整会大幅修改系统设置，请谨慎选择。')
s=s.replace('Recommended selections are for normal users and if you are unsure do NOT check anything else!', '普通用户建议使用推荐方案；不确定用途的项目，请勿额外勾选！')
# Translate standalone visible XAML text nodes without touching names or bindings.
for en,cn in translations.items():
 s=s.replace('>'+en+'<','>'+cn+'<')
# Complete UI phrases are replaced as quoted string literals only.
ui_translations=dict(line.rsplit('|',1) for line in root.joinpath('ui-translations.txt').read_text(encoding='utf-8-sig').splitlines() if line)
for en,cn in ui_translations.items():
 cn=cn.replace('“','「').replace('”','」')
 s=s.replace('"'+en+'"','"'+cn+'"')
# Preset key is also embedded in interpolated tooltips and stripped by search.
s=s.replace('Preset key: ', '预设标识：')
s=s.replace('$okButton.Content = "OK"','$okButton.Content = "确定"')
s=s.replace('Tip = "Cancel"','Tip = "取消"')
s=s.replace('This will uninstall the following applications: ', '此操作将卸载以下软件：')
s=s.replace('Show-CustomDialog -Title "About"','Show-CustomDialog -Title "关于"')
s=s.replace('Show-CustomDialog -Title "Sponsors"','Show-CustomDialog -Title "赞助者"')
s=s.replace('Author   : <a ', '作者     ：<a ').replace('UI       : <a ', '界面设计 ：<a ').replace('Runspace : <a ', '后台执行 ：<a ').replace('Version  : <a ', '版本     ：<a ')
s=s.replace('Current sponsors for ChrisTitusTech:', 'ChrisTitusTech 当前的赞助者：')
s=s.replace('An error occurred while fetching or processing the sponsors: $_`n', '获取或处理赞助者信息时出错：$_`n')
s=s.replace('''$RunningJob has not finished yet.
$queuedNote
Close the window and let it finish in the console?

WinUtil will exit on its own once it is done. If you do not, it will be
stopped and everything closes now. Cancel keeps WinUtil open.''','''$RunningJob 尚未完成。
$queuedNote
是否关闭窗口，并让任务继续在控制台中运行？

选择“是”：任务完成后 WinUtil 会自动退出。
选择“否”：停止任务并立即关闭。选择“取消”：保持 WinUtil 打开。''')
# Translate generic dialog titles while preserving MessageBox enum arguments/results.
anchor='    Write-WinUtilLog -Component "Dialog" -Message "$Title : $($Message -replace \'\\r?\\n\', \' \')"'
assert s.count(anchor)==1
s=s.replace(anchor,'''    $Title = switch ($Title) { 'Error' { '错误' }; 'Warning' { '警告' }; 'Info' { '提示' }; default { $Title } }
'''+anchor)
# ComboBox Content is localized, Tag keeps the original state/provider key.
combo_labels={'Enabled':'启用','Disabled (Compatibility)':'禁用（兼容方式）','Fully Disabled':'完全禁用',
 'Default':'默认','DHCP':'自动获取（DHCP）','Fastest':'测速选择最快',
 'Cloudflare_Malware':'Cloudflare（拦截恶意网站）','Cloudflare_Malware_Adult':'Cloudflare（拦截恶意及成人网站）',
 'Open_DNS':'OpenDNS','AdGuard_Ads_Trackers':'AdGuard（拦截广告与跟踪）','AdGuard_Ads_Trackers_Malware_Adult':'AdGuard（拦截广告、跟踪、恶意及成人网站）'}
combo_map='@{'+ '; '.join("'"+en+"'='"+cn+"'" for en,cn in combo_labels.items()) +'}'
old='$comboBoxItem.Content = $comboitem'
assert s.count(old)==1
s=s.replace(old, '$comboDisplayNames = '+combo_map+'''\n                            $comboBoxItem.Tag = $comboitem
                            $comboBoxItem.Content = if ($comboDisplayNames.ContainsKey($comboitem)) { $comboDisplayNames[$comboitem] } else { $comboitem }''')
s=s.replace('@($comboBox.Items.Content).IndexOf([string]$comboBox.Tag.State)', '@($comboBox.Items.Tag).IndexOf([string]$comboBox.Tag.State)')
s=s.replace('$selectedItem.Content -ne $this.Tag.State', '$selectedItem.Tag -ne $this.Tag.State')
s=s.replace('Set-WinUtilRegistryComboState -Registry $registry -State $selectedItem.Content','Set-WinUtilRegistryComboState -Registry $registry -State $selectedItem.Tag')
s=s.replace('$this.Tag.State = $selectedItem.Content','$this.Tag.State = $selectedItem.Tag')
s=s.replace('$this.SelectedItem = @($this.Items) | Where-Object Content -EQ $previousState | Select-Object -First 1', '$this.SelectedItem = @($this.Items) | Where-Object { $_.Tag -eq $previousState -or $_.Content -eq $previousState } | Select-Object -First 1')
s=s.replace('$dnsProvider = $sync["WPFchangedns"].text', '$dnsProvider = $sync["WPFchangedns"].SelectedItem.Tag')
# Use the standard Windows Chinese UI font for text, retaining icon fonts.
s, font_count = re.subn(r'"(FontFamily|HeaderFontFamily|ButtonFontFamily|Win11LogFontFamily)": "[^"]+"', lambda m: '"'+m.group(1)+'": "Microsoft YaHei UI, Microsoft YaHei, Segoe UI"', s)
assert font_count == 4, font_count
root.joinpath('winutil-zh-CN.ps1').write_text(s,encoding='utf-8-sig')
root.joinpath('汉化说明.txt').write_text('基于官方 Winutil 26.11.13 制作的本地汉化版，非官方中文语言包。\n已覆盖全部 239 个软件条目的悬浮说明，以及系统调整、Windows 功能、预装应用说明；补译分类、侧栏、页面提示、下拉选项、主要弹窗和动态状态。\n字体：微软雅黑 UI，回退至微软雅黑和 Segoe UI；图标保留原字体。\n保留软件品牌名称、包 ID、命令、注册表路径和内部状态标识。Windows、第三方安装器、原始诊断日志及异常详情可能仍显示来源语言。\n脚本为带 BOM 的 UTF-8，兼容 Windows PowerShell 5.1。\nverify-ui.ps1 检查语法和静态界面；review-ui.ps1 在隔离测试中构建实际界面控件，以记录桩验证 MPO 状态映射，不调用系统调整。\n运行脚本时请关闭之前的窗口后重新启动，旧窗口不会自动刷新。\n',encoding='utf-8-sig')
print('Saved:',root/'winutil-zh-CN.ps1','translated fields:',count[0])
