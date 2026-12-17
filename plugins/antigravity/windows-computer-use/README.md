# Windows Computer Use (`windows-computer-use`)

基于 [`CursorTouch/Windows-MCP`](https://github.com/CursorTouch/Windows-MCP) 封装的 Antigravity 本地插件，为 Windows 桌面提供基于 **UIA 控件树 + 屏幕视觉 + 键鼠控制** 的 Computer Use 能力。

## 前置依赖

- **系统**：Windows 10 / Windows 11
- **运行时**：已安装 [`uv`](https://docs.astral.sh/uv/)（提供 `uvx` 命令）

若未安装 `uv`，可在 PowerShell 中运行：

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## 工具暴露策略

为了与宿主自身工具分工清晰、避免重叠与越权风险，[mcp_config.json](./mcp_config.json) 启动 `windows-mcp serve --transport stdio` 时显式排除了高权限/重叠工具：

- **默认屏蔽（5 个）**：`PowerShell`、`FileSystem`、`Registry`、`Process`、`Scrape`
- **默认启用（15 个桌面 GUI 工具）**：`App`、`DisplayInventory`、`Snapshot`、`Screenshot`、`Click`、`Type`、`Scroll`、`Move`、`Shortcut`、`Wait`、`WaitFor`、`MultiSelect`、`MultiEdit`、`Clipboard`、`Notification`
- **隐私与编码**：已固定 `ANONYMIZED_TELEMETRY=false` 与 `PYTHONIOENCODING=utf-8`。

## 本地维护与安装

> 注意：在 Windows 上 Antigravity 的插件扫描器不会识别 Directory Junction（`mklink /J`），建议使用 `plugins.json` 挂载仓库目录或直接复制。

### 方式 A：通过 `plugins.json` 挂载仓库 `plugins/antigravity` 目录（推荐 Windows 开发期）

无需复制文件，改动仓库后直接在客户端生效。修改 `skills/desktop/windows-computer-use/SKILL.md` 后可先运行 `./scripts/sync-antigravity.sh` 同步副本；并在 `%USERPROFILE%\.gemini\config\plugins.json` 中注册：

```json
{
  "entries": [
    { "path": "D:/Github/mt-skills/plugins/antigravity" }
  ]
}
```

### 方式 B：同步脚本或直接复制

- 在 Git Bash / WSL 等支持符号链接的环境下运行根目录 `./scripts/sync-antigravity.sh`；
- 或直接将整个 `plugins/antigravity/windows-computer-use` 目录复制到 `%USERPROFILE%\.gemini\config\plugins\windows-computer-use\`。

## 在 Antigravity 中管理

- 在 Plugins / Customizations 界面找到 **Windows Computer Use** 即可随时一键开启或关闭，无需手动编辑 `config.json`。
- 可在 **Additional Options (`...`) > MCP Servers** 查看 `windows-computer-use` 的连接状态与已暴露工具列表。
- 如首次挂载后 UI 列表尚未刷新，刷新插件面板或重启 Antigravity 客户端即可出现；Agent 的下一轮对话即可自动发现内置的 `windows-computer-use` Skill。

## 常见问题

- **首次启动较慢**：首次执行 `uvx windows-mcp` 会拉取并缓存 Python 依赖，后续启动会走本地 `uv` 缓存。
- **缓存损坏或工具列表异常**：执行 `uvx cache clean` 后重新启用插件即可。
