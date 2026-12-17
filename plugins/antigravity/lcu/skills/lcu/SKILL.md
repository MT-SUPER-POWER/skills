---
name: lcu
description: macOS / Linux 桌面与浏览器 GUI 自动化（Computer Use），基于 LCU（解耦版 Codex `cua_repl` 运行时），通过 `js` / `js_reset` 操作原生桌面应用或已启用的 Chrome 标签页。适用于原生桌面界面检查、跨应用 GUI 操作与视觉验证；纯网页交互优先使用 `browser` 子代理，命令行与代码读写优先使用宿主原生工具。
---

# LCU（macOS / Linux Computer Use）

通过 `lcu` MCP Server 在 macOS（Apple Silicon）与 Linux 桌面上执行 GUI 检查与操作。它由本地 `~/.local/share/lcu/current` 复用 ChatGPT 桌面端的 `cua_repl` 运行时，配合 `SessionStart` / `PreInvocation` / `Stop` 生命周期钩子注入指令并收尾回合。

## 1. 适用边界与工具选型

- **用这个 Skill**：
  - 检查或操作原生 macOS / Linux 桌面应用、系统设置窗口或文件选择框；
  - 验证未暴露调试端口的桌面端应用界面（Electron 壳、悬浮窗、系统状态栏等）；
  - 跨应用协作操作，或使用已授权的 Chrome 扩展标签页交互。
- **不用这个 Skill（选更轻更稳的内置路径）**：
  - **纯网站 / localhost Web UI**：优先交给 `browser` 子代理；
  - **已开启 CDP 调试端口的页面 / Electron WebView**：优先用 `Chrome DevTools` 插件；
  - **命令行、代码读写与搜索**：始终优先使用宿主自带的终端与文件工具。

## 2. 可用工具与启动规范

| 工具名 | 核心用途 | 关键约束 |
| :--- | :--- | :--- |
| **`js`** | 在初始化后的 `cua_repl` 运行时执行 JavaScript（支持 `code`、`timeout_ms`、`title`） | 首次调用或 `js_reset` 之后，**只执行单个入口调用**（不附带额外等待、截图或其他 API 调用），先阅读返回的文档与初始 UI 状态再继续 |
| **`js_reset`** | 重置 `cua_repl` 运行时状态 | 当运行时异常、上下文损坏或需要重新初始化环境时调用 |

### 标准入口与输出规范

1. **查看可用表面与桌面状态**：
   ```javascript
   await cua.getState();
   ```
2. **按名称、Bundle ID 或 `.app` 路径获取目标应用**：
   ```javascript
   let app = await cua.getApp("Example App");
   ```
3. **补充输出规则**：
   - 上述入口调用已自带文档与界面状态输出，**不要**再用 `nodeRepl.write` 或 `nodeRepl.emitImage` 重复包裹它们的返回值；
   - 仅在需要追加自定义文本或图片结果时，使用 `nodeRepl.write(value)` 与 `await nodeRepl.emitImage(image)`；
   - 如果对话上下文来自摘要恢复，继续操作前先执行 `await cua.rewriteDocumentation()` 获取完整 API 文档。

## 3. 应用授权流程（Antigravity 特性）

Antigravity 无法弹出原生 MCP 表单审批窗口，首次操作某个桌面应用时按以下流程授权：

1. 当工具返回需要用户批准操作 `<App>` 时，在终端执行：
   ```bash
   lcu apps allow "<App>"
   ```
   （终端会触发 macOS Touch ID 或系统密码确认；**务必给该命令设置至少 300 秒超时**，等待用户完成确认，然后再重试原 `js` 调用。）
2. 若命令超时、被拒绝或无人值守，立即停止并请用户在本地终端自行执行授权。
3. **权限持久化提示**：通过 `lcu apps allow` 授予的权限会持续有效直到显式撤销。任务完成后提醒用户可用以下命令查看或收回权限：
   ```bash
   lcu apps                 # 查看当前已长期授权的应用
   lcu apps revoke "<App>"  # 撤销指定应用的权限
   ```

## 4. 安全与隐私边界

- **严禁交互以下敏感界面**（遇到后立即停止操作并请用户接管）：
  - 密码管理器、系统或第三方账号登录/授权/2FA 弹窗；
  - 支付、转账、消费下单页面；
  - 任何 CAPTCHA、滑块或人机验证。
- **高风险/不可逆操作前必须确认**：删除文件、卸载软件、修改系统关键配置、对外发送消息/邮件、公开发布内容等操作前，先停止操作并向用户明确确认。
- **克制打扰**：仅操作任务相关窗口，不随意关闭或干扰用户当前正在使用的其他软件。

## 5. 常见排障

- **MCP 未连接或报错运行时缺失**：确认已安装官方 ChatGPT 桌面端且 `~/.local/share/lcu/current` 存在（可通过环境变量 `LCU_HOME` 覆盖默认路径）。
- **无法读取窗口或点击无效**：检查系统设置中的 **辅助功能（Accessibility）** 与 **屏幕录制（Screen Recording）** 权限是否已授予对应宿主/运行时。
- **运行时状态异常或卡死**：先调用 `js_reset`，再用单个 `await cua.getState()` 重新初始化；若上一轮提示仍在收尾桌面锁，等待几秒后重试。
