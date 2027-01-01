# Blender for Codex

在 Codex 中读取 Blender 场景，调用建模、材质、布光、动画和导出工具。插件包含 Blender Lab 官方服务端与配套扩展，以及 Proyecto 26 的完整社区 Skills。无需单独注册全局 MCP 服务。

## 安装

需要可从终端运行的 Codex CLI、[uv](https://docs.astral.sh/uv/getting-started/installation/) 和 Blender 5.2+。首次启动时 uv 会根据锁文件下载 Python 依赖并构建本地服务端，可能需要几分钟。

在本仓库根目录运行以下命令。

```sh
codex plugin marketplace add .
codex plugin add blender@mt-skills
codex mcp get blender
```

最后一条命令显示 Codex 注册的服务和安装目录。新开会话，输入「检查 Blender 连接，先只读列出场景对象」。如果尚未装过扩展，可使用下面任一方式。

- **图形界面**　在 Blender 的 Preferences → Add-ons → Install from Disk 中选择 [blender-addon.zip](blender-addon.zip)，启用 MCP。
- **命令行**　关闭 Blender，在上面输出的插件安装目录中运行以下命令。第二条会将扩展安装到 Blender 的 `user_default` 仓库并启用，写入用户偏好。已通过 Blender Lab 安装 MCP 的用户请先核对版本，避免重复安装。

```sh
uv run --locked --script server.py --doctor
uv run --locked --script server.py --install-addon
```

**权限**　[官方 MCP](https://www.blender.org/lab/mcp-server/) 允许本机客户端以 Blender 用户权限执行 Python。扩展默认开启 Auto Start。建议仅在需要时手动启动，保持监听地址为 localhost，先保存重要场景。使用受信任的文件和脚本，敏感工作可放在隔离环境。卸载 Codex 插件不会禁用 Blender 内的扩展。

## 检查连接

1. `--doctor` 检查服务端依赖和本地 Blender 路径。自动查找 PATH、Windows Steam 和常规安装目录。找不到或有多个版本时，在启动 Codex 的环境中设置 `BLENDER_PATH` 为可执行文件的绝对路径。
2. 打开 Blender，在 MCP 扩展偏好中确认已启动。官方扩展要求 Blender 允许在线访问。默认端口为 9876，自定义端口时同步设置 `BLENDER_MCP_PORT` 并重启 Codex。
3. 调用 `get_objects_summary` 确认当前场景能响应。只有这一步成功才表示已连上 Blender。若工具缺失，检查 `codex mcp get blender` 中的工作目录、uv 是否在 PATH，以及有无同名的全局 MCP。

## 更新上游

在仓库根目录使用 Python 3.11+、支持 `git archive --mtime` 的 Git 和 uv。默认命令离线校验。传入明确的 Git 引用才会联网更新，可单独更新任一来源，也可同时指定两项。

```sh
python scripts/sync-blender.py
python scripts/sync-blender.py --skills main
python scripts/sync-blender.py --mcp v1.0.3
uv run --script scripts/test-blender.py
```

- `--skills` 替换上游完整的 `skills/` 树及 MIT 许可，保留本仓库维护的 `skills/blender-setup/`。不要直接编辑第三方快照。脚本发现本地快照变化会停止，避免覆盖。用上游提交号代替 `main` 可精确回放。
- `--mcp` 从同一发行版打包 `mcp/` 和 `addon/blender_mcp_addon/`，检查两端版本匹配，再更新 `server.py.lock`。优先使用发行标签。两个 ZIP 均为可读源码，解压即可审查。
- [upstreams.json](upstreams.json) 记录来源、提交、版本和 SHA-256。更新后审查脚本、许可与依赖变化，运行测试，发布前递增 [.codex-plugin/plugin.json](.codex-plugin/plugin.json) 中的版本并重新安装。若扩展也有更新，在 Blender 端同步升级。
- 测试使用临时用户配置、后台 Blender 和独立的本机端口，验证工具发现、API 文档、场景查询和社区脚本。可传 `--plugin <安装目录>` 验证 Codex 缓存的副本。视口截图与视觉质量需在交互窗口另测。

## 来源与许可

- [Proyecto 26 / Blender AI Plugin](https://github.com/proyecto26/blender-ai-plugin) 的 Skills、参考资料、脚本保留[原 MIT 许可](LICENSE.skills.txt)，包括 arjun988 开始的 blender-skills 项目署名。
- [Blender Lab / blender_mcp](https://projects.blender.org/lab/blender_mcp) 的服务端与扩展按 [GPL-3.0-or-later](GPL-3.0.txt) 分发，保留 Blender Authors 的源码与声明。两个 ZIP 内的文件均来自所记录的 Git 树。
- 包内 [Blender Manual](https://docs.blender.org/manual/en/dev/) 由 [Blender Documentation Team](https://projects.blender.org/blender/documentation) 编写，除另有说明外采用 [CC BY-SA 4.0 或更高版本](https://creativecommons.org/licenses/by-sa/4.0/)，详见服务端包内的 `blmcp/data/manual/copyright.rst`。
