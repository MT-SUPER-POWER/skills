---
name: windows-computer-use
description: Windows 桌面 GUI 视觉检查与交互操作（Computer Use），基于 Windows-MCP 通过 UI Automation (UIA) 控件树与屏幕截图操作原生桌面窗口。当需要控制 Electron 原生壳（系统托盘、文件选择框、无调试端口窗口）、第三方桌面软件或做全局屏幕视觉验证时使用；纯网页交互优先使用 browser 子代理，纯命令与代码文件读写优先使用宿主原生工具。
---

# Windows Computer Use

通过 `windows-computer-use` MCP Server 对 Windows 桌面进行“看屏 + 操作”。它优先借助 **Windows UI Automation (UIA)** 获取控件树和可交互标签，同时支持视觉截图与标准键鼠控制。

## 1. 适用边界与工具选型

- **用这个 Skill**：
  - 验证尚未暴露 CDP / 调试端口的桌面端应用界面（Electron 主窗口、悬浮窗、任务栏歌词等）；
  - 操作 OS 原生控件（Windows 文件/目录选择对话框、系统托盘菜单、原生系统设置窗口）；
  - 操作第三方 Windows 桌面程序，或跨应用拖拽/多窗口协同测试。
- **不用这个 Skill（选更轻更稳的内置路径）**：
  - **纯网站 / localhost Web UI**：优先交给 `browser` 子代理；
  - **Electron 内置 WebView 深度 DOM/Network 调试**：如已开启 `--remote-debugging-port`，优先用 `Chrome DevTools` 插件；
  - **命令行、代码读写与搜索**：始终优先用宿主自带的终端与文件工具。为避免重复与提权风险，本插件已默认屏蔽 `PowerShell`、`FileSystem`、`Registry`、`Process`、`Scrape`。

## 2. 可用工具速查（共 15 个 GUI 工具）

| 类别 | 工具名 | 核心用途与关键参数 |
| :--- | :--- | :--- |
| **屏幕观察** | `Snapshot` | 获取当前桌面窗口列表、聚焦状态、UIA 可交互控件（带 `label` 与坐标）。需看画面效果时设 `use_vision=true`；需干净无标注截图设 `use_annotation=false`；检查 Web/Electron 页面内容可设 `use_dom=true`；多屏可传 `display=[0]` |
| **纯视觉** | `Screenshot` | 快速截屏（跳过 UIA 树提取）。注意：返回图像可能被缩放，若手动换算像素坐标需乘以「原屏分辨率 / 展示图分辨率」 |
| **显示器** | `DisplayInventory` | 查看各显示器编号、工作区范围、分辨率及 DPI 缩放比例 |
| **窗口控制** | `App` | `mode="launch"`（开始菜单应用名）、`launch_executable`（精确可执行路径）、`resize`（调整尺寸）、`switch`（切到目标窗口并置顶聚焦） |
| **等待同步** | `WaitFor` | 轮询 UIA 条件直到满足，避免盲目重试：`text_exists` / `active_window` / `element_exists` / `element_enabled` / `focused_element`（支持 `use_dom=true`） |
| **固定等待** | `Wait` | 仅在无明确 UIA 特征可等时按秒短暂暂停（如动画收尾） |
| **鼠标输入** | `Click` | 支持传控件 `label`（首选）或坐标 `loc=[x, y]`；支持 `button="left"|"right"|"middle"` 与 `clicks=0`（仅悬停）/ `1` / `2` |
| **文本输入** | `Type` | 对指定 `label` 或坐标输入文本；支持 `clear=true` 先清空、`press_enter=true` 回车、`caret_position="start"|"end"|"idle"` |
| **指针移动** | `Move` | 移动光标或拖拽（`drag=true` 可配合 `from_loc=[x, y]` 原子完成拖拽） |
| **滚轮滑动** | `Scroll` | 在目标 `label`/坐标/当前光标处执行垂直或水平滚动（`wheel_times` 控制幅度） |
| **快捷键** | `Shortcut` | 发送组合键，如 `"ctrl+c"`、`"ctrl+v"`、`"alt+tab"`、`"escape"` |
| **批量操作** | `MultiSelect` | 一次选中多个列表项/复选框（可选 `press_ctrl=true`） |
| **批量填写** | `MultiEdit` | 按 `labels=[[label, text], ...]` 或 `locs` 一次性填写多个输入框 |
| **剪贴板** | `Clipboard` | 读写纯文本剪贴板（`mode="get"|"set"`）；复杂中文输入不稳定时可先设剪贴板再 `Shortcut("ctrl+v")` |
| **系统通知** | `Notification` | 发送 Windows Toast 桌面通知（长耗时可视化任务收尾提醒等） |

## 3. 标准操作循环

1. **定屏与置顶**：多显示器环境先查 `DisplayInventory`；操作指定程序前先用 `App(mode="switch", ...)` 把目标窗口提到前台，确认窗口标题无误。
2. **先看后动（首选 `Snapshot`）**：
   - 一般按钮/菜单/输入框交互：直接调用 `Snapshot`（无需每次开 `use_vision=true` 也能拿到精确控件 `label`）。
   - 需要检查样式、封面图、动态视频帧、对齐错位等视觉问题：设 `use_vision=true`；若标注框遮挡检查细节，加 `use_annotation=false`。
3. **优先按 `label` 点击/输入**：只要 `Snapshot` 返回了稳定 `label`，`Click` / `Type` / `Move` 就传 `label`，避免多屏 DPI 或窗口微移导致坐标点偏。
4. **条件等待替代连拍**：发起启动、导航、加载动作后，调用 `WaitFor` 等条件成立，再补一次 `Snapshot` 或 `Screenshot` 确认最终界面状态。

## 4. 安全与隐私边界

- **严禁交互以下敏感界面**（遇到后立即停止操作并请用户接管）：
  - 密码管理器、系统或第三方账号登录/授权/2FA 弹窗；
  - UAC 管理员权限确认框、安全软件拦截框；
  - 支付、转账、消费下单页面；
  - 任何 CAPTCHA、滑块或人机验证。
- **高风险/不可逆操作前必须确认**：删除文件、卸载软件、修改系统关键配置、对外发送消息/邮件、公开发布内容等操作前，先停止操作并向用户明确确认。
- **克制打扰**：只操作任务相关的窗口，不要随意切换或关闭用户正在使用的其他软件；不要把敏感凭据或长段隐私留在系统 `Clipboard` 中。

## 5. 常见排障

- **工具无法启动 / 连接失败**：确认本机终端能执行 `uvx --version`；未安装 `uv` 时请用户先安装。
- **`uvx windows-mcp` 卡住或工具列表异常**：可在用户确认后执行 `uvx cache clean` 清空缓存并重新打开插件开关或重启会话。
- **多屏高 DPI 点击偏移**：改用 `Snapshot` 返回的控件 `label`；若必须用 `Screenshot` 纯截图算坐标，务必对齐该屏真实分辨率与返回图尺寸比例，并在 `Snapshot` 时指定 `display=[index]` 缩小范围。
