# LCU (`lcu`)

基于 [`amontlabs/lcu`](https://github.com/amontlabs/lcu) 封装的 Antigravity 本地插件，将 LCU 的 **MCP Relay + 生命周期 Hooks + 使用规范 Skill** 打包为单一可开关插件，适用于 macOS（Apple Silicon）与 Linux。

## 前置依赖

- **官方桌面端**：已安装官方 ChatGPT 桌面端（提供底层 `cua_repl` 运行时）
- **LCU 运行时**：已将 LCU 安装在 `~/.local/share/lcu/current`（可通过环境变量 `LCU_HOME` 自定义路径）
- **系统权限（macOS）**：已在系统设置中授予 **辅助功能（Accessibility）** 与 **屏幕录制（Screen Recording）** 权限

## 插件包含内容

- `mcp_config.json` + `scripts/lcu-mcp.sh`：通过 `exec` 启动 `antigravity.mjs` MCP Relay，保持父进程 PID 与 Antigravity Language Server 一致，使 Hook Relay 的 Unix Socket 查找正常工作；
- `hooks.json` + `scripts/lcu-hook.sh`：注册 `SessionStart`、`PreInvocation`、`Stop` 钩子，用于注入 `cua_repl` 初始指令并在回合结束时回收会话状态；
- `skills/lcu/SKILL.md`：规定 `js` / `js_reset` 入口规范、`lcu apps allow` Touch ID 授权流程与敏感界面安全边界。

> 提示：将 `lcu` 迁入插件后，它的 MCP 服务与生命周期 Hooks 会**跟随插件开关同步生效**——在 Antigravity 插件页关闭 `lcu`，对应 MCP 工具与 Hooks 会一并停用；若之前在 `~/.gemini/config/mcp_config.json` 和 `hooks.json` 里写过全局 `lcu` 配置，需迁出以免重复加载。

## 按需挂载（推荐 `plugins.json`）

建议通过 `~/.gemini/config/plugins.json` 按需选择本机需要的插件（例如在 macOS 上只挂载 `lcu` 与 `neko-companion`，排除 `windows-computer-use`）：

```json
{
  "entries": [
    {
      "path": "/Users/momo/Documents/Github/skills/plugins/antigravity",
      "include_only": [
        "lcu",
        "neko-companion"
      ]
    }
  ]
}
```

也可以在仓库根目录运行：

```bash
./scripts/sync-antigravity.sh --plugins-json lcu neko-companion
```

## 常见排障

- **提示找不到 LCU 运行时**：确认 `~/.local/share/lcu/current/bin/lcu` 存在，或设置 `LCU_HOME` 指向正确目录；`lcu-hook.sh` 在缺失运行时会按 fail-open 返回 `{}`，不会阻塞正常对话。
- **管理已授权的桌面应用**：
  ```bash
  lcu apps                 # 查看当前已授权的应用
  lcu apps allow <App>     # 通过 Touch ID / 密码授权指定应用
  lcu apps revoke <App>    # 撤销授权
  ```
