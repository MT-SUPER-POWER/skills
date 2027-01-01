# skills

个人 AI Agent 技能（Skills）、常驻规则（Rules）与多端插件（Plugins）上游仓库，按领域分类沉淀，并适配多端插件打包结构。

## 目录结构

```text
skills/
├── skills/                         # 单一事实来源（SSOT）：按领域分类的 Skill
│   ├── desktop/
│   │   ├── lcu/
│   │   │   └── SKILL.md            # macOS / Linux 桌面 GUI 自动化（LCU / cua_repl）规范
│   │   └── windows-computer-use/
│   │       └── SKILL.md            # Windows 桌面 GUI 视觉检查与 UIA 操作规范
│   ├── persona/
│   │   └── neko-companion/
│   │       └── SKILL.md            # @ZipZipPipe《大AI和小AI们》Gemini 娘（小基米 / 哈基米）完整档案
│   ├── visualization/
│   │   ├── lieflat-charts/         # 76 张模板图表生成（48 Editorial + 28 Ops/原生 SVG）
│   │   └── show-me/                # 伪代码、调用链与轻量可视化解释说明
│   └── workflow/
│       └── git-conventions/        # Conventional Commits 规范与会话级安全提交约束
├── rules/                          # 单一事实来源（SSOT）：按领域分类的常驻规则
│   └── persona/
│       └── neko-persona.md         # 日常工程搭子对话风格与严格边界
├── plugins/                        # 各端插件适配器（按 Harness 分目录）
│   ├── antigravity/                # Google Antigravity 插件格式（plugin.json + skills/ + rules/ + hooks.json + mcp_config.json）
│   │   ├── lcu/
│   │   ├── neko-companion/
│   │   └── windows-computer-use/
│   ├── claude/                     # （预留）Claude Code 插件格式（.claude-plugin/plugin.json）
│   └── codex/
│       └── blender/                # Blender Lab MCP、扩展、社区 Skills 和本地接入指南
├── .agents/plugins/marketplace.json # Codex 本地插件市场 mt-skills
└── scripts/
    ├── sync-antigravity.sh         # 将 SSOT 同步到 Antigravity 插件并按需选择挂载到本机
    ├── sync-blender.py             # 校验或分别同步两个 Blender 上游
    └── test-blender.py             # 在临时 Blender 配置中验证 MCP
```

## 当前已收录内容

- **[Blender（Codex 插件）](plugins/codex/blender/README.md)**
  打包官方 Blender Lab MCP 服务端和配套扩展，完整保留 Proyecto 26 的社区技能、参考资料和 Python 脚本。第三方快照直接存放在插件内，版本及校验值见 [upstreams.json](plugins/codex/blender/upstreams.json)。

- **`persona/neko-companion`（Antigravity 插件：`neko-companion`）**
  - 内置 B 站画师 `@ZipZipPipe`《大AI和小AI们》Gemini 娘（小基米 / 哈基米）设定与同宇宙邻居梗；
  - 包含**常驻工程搭子档**（写代码、修 Bug 时专业纯净又不失活人俏皮感）与**高浓度猫娘档**（闲聊陪伴）；
  - 严禁括号/星号动作描写，正式代码块与文档正文保持 100% 纯净。
- **`desktop/lcu`（Antigravity 插件：`lcu`）**
  - 基于 [`amontlabs/lcu`](https://github.com/amontlabs/lcu) 封装的 macOS / Linux 桌面自动化（Computer Use）插件；
  - 将 `lcu` MCP Relay、`SessionStart` / `PreInvocation` / `Stop` 生命周期 Hooks 与使用规范打包为单一可开关插件；
  - 内置 `exec` 进程链保活、缺失运行时 fail-open 保护与 `lcu apps allow` Touch ID 授权流程。
- **`desktop/windows-computer-use`（Antigravity 插件：`windows-computer-use`）**
  - 基于 `CursorTouch/Windows-MCP` 封装的 Windows 桌面自动化（Computer Use）插件；
  - 默认排除 `PowerShell`、`FileSystem`、`Registry`、`Process`、`Scrape`，保留 15 个纯桌面 GUI 与 UIA 工具；
  - 内置 UIA `Snapshot` 优先交互流与敏感界面安全边界约束。
- **`workflow/git-conventions`**
  - 规范 Conventional Commits 提交格式与结构化正文，约束会话级精准暂存与防破坏性 Git 默认原则。
- **`visualization/show-me`**
  - 用伪代码、控制流树、组件结构图和精简 HTML 可视化工件直观讲清复杂方案，减轻纯文字阅读负担。
- **`visualization/lieflat-charts`**
  - 保留 48 张 Lieflat Editorial/Glance/Basics/Interactive 模板并扩展 28 张 Ops/原生 SVG 模板，支持数据叙事与运维监控可视化生成。

## 本地安装（Codex）

在仓库根目录运行以下命令，需要 Codex CLI、[uv](https://docs.astral.sh/uv/) 和 Blender 5.2+。

```sh
codex plugin marketplace add .
codex plugin add blender@mt-skills
```

在新会话里让 Codex「检查 Blender 连接」。首次连接还需要在 Blender 里启用随包扩展。参见[安装、权限和同步说明](plugins/codex/blender/README.md)。

## 本地维护与按需挂载（Antigravity）

支持按本机平台或个人需求**选择性挂载**，不必把仓库里的全部插件一股脑装进同一台机器。

### 方式 A：通过 `~/.gemini/config/plugins.json` 按需挂载（推荐，跨平台通用）

在仓库根目录执行同步并写入 `include_only` 白名单（脚本会自动清理仓库对应的旧软链，避免重复加载）：

```bash
# macOS / Linux（挂载 lcu 与猫娘，排除 windows-computer-use）
./scripts/sync-antigravity.sh --plugins-json lcu neko-companion
```

会在 `~/.gemini/config/plugins.json` 中生成或更新对应条目：

```json
{
  "entries": [
    {
      "path": "/Users/momo/Documents/Github/skills/plugins/antigravity",
      "include_only": ["lcu", "neko-companion"]
    }
  ]
}
```

Windows 下可直接配置 `%USERPROFILE%\.gemini\config\plugins.json`：

```json
{
  "entries": [
    {
      "path": "D:/Github/skills/plugins/antigravity",
      "include_only": ["windows-computer-use", "neko-companion"]
    }
  ]
}
```

### 方式 B：选择性软链或仅同步副本

```bash
# 仅把 skills/ 与 rules/ 源文件同步到 plugins/antigravity/*/
./scripts/sync-antigravity.sh --sync-only

# 仅软链指定插件到 ~/.gemini/config/plugins/（省略参数时按当前 OS 自动选默认列表）
./scripts/sync-antigravity.sh lcu neko-companion
```

> Windows 提示：Windows Directory Junction（`mklink /J`）不会被 Antigravity 插件扫描器识别；推荐使用上方的 `plugins.json` + `include_only` 方式直接挂载仓库目录（保持单一源码源）。

## 新增分类与多端扩展

- **新增 Skill / Rule**：在 `skills/<category>/<skill-name>/SKILL.md` 和 `rules/<category>/` 下添加分类目录，并在 `scripts/sync-antigravity.sh` 中补一条同步映射即可。
- **扩展 Claude Code / Codex**：在 `plugins/claude/<plugin-name>/.claude-plugin/plugin.json` 或 `plugins/codex/<plugin-name>/.codex-plugin/plugin.json` 复用同一份 `skills/` 源文件。

## TODO

- 新增 UML、架构 Design 的图到 lieflat-chart，提供更多的图模板，方便其他的 skills 使用。
- /show-me 主要的 idea 就是减少文字阅读带来的负担，希望能通过伪代码，图形的方式，让 Agent 的 idea 和我们对接
  - 所以，我希望能够完善 /lieflat-chart 的图模板，接入一些适合 /show-me 的绘图
