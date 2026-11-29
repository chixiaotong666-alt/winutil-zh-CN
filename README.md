# WinUtil 简体中文汉化版

基于 [Chris Titus Tech Windows Utility（WinUtil）](https://github.com/ChrisTitusTech/winutil) **26.11.13** 制作的非官方简体中文 PowerShell 版本。

提供中文界面、软件悬浮说明及微软雅黑字体。保留上游项目署名和 MIT 许可证。本项目不代表上游官方，也不是独立开发的系统优化工具。

![中文界面预览](docs/apps-preview.png)

## 下载与运行

1. 下载本仓库的 `winutil-zh-CN.ps1`，或者通过 **Code → Download ZIP** 下载并解压。
2. 打开 **Windows PowerShell 5.1（管理员）**。
3. 在脚本所在目录执行：

   ```powershell
   & .\winutil-zh-CN.ps1
   ```

也可以指定完整路径，例如：

```powershell
& "D:\winutil\winutil-zh-CN.ps1"
```

如果系统执行策略阻止本地脚本，可仅对本次启动指定策略：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "D:\winutil\winutil-zh-CN.ps1"
```

更新脚本后请关闭旧窗口再启动。已经打开的窗口不会自动刷新。

上游支持 Windows 10 / 11；本汉化版在 Windows 11、Windows PowerShell 5.1 下完成界面构建和本地化验证。无需将脚本打包成 EXE。

## 汉化范围

| 内容 | 覆盖情况 |
| --- | ---: |
| 软件条目悬浮说明 | 239 条，全部覆盖 |
| 安装侧栏说明 | 11 条 |
| 系统调整说明 | 66 条 |
| Windows 可选功能说明 | 10 条 |
| 预装应用说明 | 34 条 |

共检查 **360 条非空说明**，并补译分类标题、主要按钮、页面说明、右键提示、主要确认弹窗、下拉选项和动态状态文字。字体使用 `Microsoft YaHei UI`，回退至微软雅黑和 Segoe UI；图标字体保留原设置。

![CPU-Z 中文说明预览](docs/tooltip-cpuz.png)

软件品牌名、包 ID、URL、命令和内部状态标识保留原文。原始诊断日志、系统异常及第三方安装器输出可能仍使用来源语言，不承诺所有运行时输出均为中文。

## 功能与系统设置

软件安装、系统调整、Windows 功能管理、更新策略和 Windows 11 镜像制作来自上游 WinUtil。

汉化本身不会自动执行系统调整。功能是否生效和适用条件遵循上游实现；系统调整、应用移除、更新禁用及启动 U 盘制作等操作请先阅读界面说明，再按需选择。禁用更新期间也不会安装安全更新；写入启动 U 盘会清除目标盘数据。

## 构建

仓库包含固定版本的上游脚本和汉化数据。使用 Python 3.9 或更新版本，无需额外 Python 依赖：

```powershell
python .\localize.py
```

生成的 `winutil-zh-CN.ps1` 使用带 BOM 的 UTF-8，兼容 Windows PowerShell 5.1。脚本从自身目录读取文件，不依赖作者电脑上的盘符或用户名。

| 文件 | 用途 |
| --- | --- |
| `winutil-zh-CN.ps1` | 可直接运行的中文脚本 |
| `upstream/winutil.ps1` | 上游 26.11.13 原版脚本 |
| `upstream/provenance.json` | 上游版本、提交和脚本 SHA-256 |
| `localize.py` | 汉化构建脚本 |
| `app-descriptions-zh.txt` | 239 个软件的中文说明 |
| `config-descriptions-zh.txt` | 功能、预装应用等中文说明 |
| `ui-translations.txt` | 动态提示及主要弹窗译文 |
| `audit-localization.py` | 翻译覆盖与配置差异检查 |
| `tests/` | Windows PowerShell / WPF 验证脚本 |
| `docs/review-record.txt` | 本地化自查记录 |

修改翻译后重新运行构建。升级上游版本时，需要重新核对字段、内部标识和功能行为，不能直接用新脚本覆盖固定的上游输入。

## 验证

在 Windows 上运行：

```powershell
python .\audit-localization.py
powershell.exe -NoProfile -STA -File .\tests\verify-ui.ps1
powershell.exe -NoProfile -STA -File .\tests\review-ui.ps1
```

验证包括：

- PowerShell 5.1 语法检查与实际 WPF XAML 加载。
- 六个隐藏页签的内部路由、原始分类标识保持一致。
- 配置中的包 ID、执行脚本、注册表路径和值与上游一致。
- 在隔离测试中构建全部软件卡片和四个配置面板，并检查中文说明。
- 中文说明搜索、软件分类筛选、MPO 状态和 DNS 选项映射。

界面测试以固定状态读取和记录桩替代系统写入，不执行优化、安装、卸载或磁盘操作。上述验证不等同于在全部 Windows 版本上验证每个系统调整的实际效果。

## 来源与许可证

- 上游：[ChrisTitusTech/winutil](https://github.com/ChrisTitusTech/winutil)
- 基础版本：[26.11.13](https://github.com/ChrisTitusTech/winutil/releases/tag/26.11.13)
- 基础提交：`74607a0613d817eeb5cb35d187b5d7b31e23f386`
- 许可证：[MIT](LICENSE)

上游版权所有者及原始作者署名保留，详见 [NOTICE.md](NOTICE.md)。
