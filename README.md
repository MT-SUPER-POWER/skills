# skills

个人 AI Agent 技能（Skills）、常驻规则（Rules）与多端插件（Plugins）上游仓库，按领域分类沉淀，并适配多端插件打包结构。

## 目录结构

```text
skills/
├── skills/                         # 单一事实来源（SSOT）：按领域分类的 Skill
│   ├── desktop/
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
│   ├── antigravity/                # Google Antigravity 插件格式（plugin.json + skills/ + rules/ + mcp_config.json）
│   │   ├── neko-companion/
│   │   └── windows-computer-use/
│   ├── claude/                     # （预留）Claude Code 插件格式（.claude-plugin/plugin.json）
│   └── codex/                      # （预留）Codex CLI 插件格式（.codex-plugin/plugin.json）
└── scripts/
    └── sync-antigravity.sh         # 将 SSOT 同步到 Antigravity 插件并软链挂载到本机
```

## 当前已收录内容

- **`persona/neko-companion`（Antigravity 插件：`neko-companion`）**
  - 内置 B 站画师 `@ZipZipPipe`《大AI和小AI们》Gemini 娘（小基米 / 哈基米）设定与同宇宙邻居梗；
  - 包含**常驻工程搭子档**（写代码、修 Bug 时专业纯净又不失活人俏皮感）与**高浓度猫娘档**（闲聊陪伴）；
  - 严禁括号/星号动作描写，正式代码块与文档正文保持 100% 纯净。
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

## 本地维护与同步（Antigravity）

在仓库里修改 `skills/` 或 `rules/` 下的源文件后，运行同步脚本即可一键更新插件副本并软链到本机 `~/.gemini/config/plugins/`：

```bash
./scripts/sync-antigravity.sh
```

脚本会完成两件事：
1. 将 `skills/` 与 `rules/` 的源文件同步到 `plugins/antigravity/*/`（仓库内保留真实文件副本，方便跨平台与 GitHub 直接浏览安装）；
2. 将 `plugins/antigravity/*` 软链到 `~/.gemini/config/plugins/`，在 Antigravity 的 **Plugins** 页面即可一键开关整套插件。

> Windows 提示：Windows Directory Junction（`mklink /J`）不会被 Antigravity 插件扫描器识别；开发期推荐在 `%USERPROFILE%\.gemini\config\plugins.json` 的 `entries` 中直接挂载仓库的 `plugins/antigravity` 目录（保持单一源码源）。

## 新增分类与多端扩展

- **新增 Skill / Rule**：在 `skills/<category>/<skill-name>/SKILL.md` 和 `rules/<category>/` 下添加分类目录，并在 `scripts/sync-antigravity.sh` 中补一条同步映射即可。
- **扩展 Claude Code / Codex**：在 `plugins/claude/<plugin-name>/.claude-plugin/plugin.json` 或 `plugins/codex/<plugin-name>/.codex-plugin/plugin.json` 复用同一份 `skills/` 源文件。

## TODO

- 新增 UML、架构 Design 的图到 lieflat-chart，提供更多的图模板，方便其他的 skills 使用。
- /show-me 主要的 idea 就是减少文字阅读带来的负担，希望能通过伪代码，图形的方式，让 Agent 的 idea 和我们对接
  - 所以，我希望能够完善 /lieflat-chart 的图模板，接入一些适合 /show-me 的绘图
