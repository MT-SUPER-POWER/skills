# Lieflat Charts Enhanced · 76 张模板统一使用指南

本文件确保每张正式模板都有：**示例位置、适用场景和使用建议**。详细数据契约仍以 `catalog.md`、`docs/EDITORIAL_CATALOG.md` 与 `docs/OPS_CATALOG.md` 为准。

| 编号 | 图表 | 体系 | 适用场景 | 使用建议 | 示例 |
|---|---|---|---|---|---|
| G1 | Range Capsules | Glance | 周报 dashboard | 适合每个时间点都有 min/max 的区间；不要用它代替单值趋势。 | `templates/glance-gallery.html · 搜索卡内标题 “Daily active range”` |
| G2 | Petal Rose | Glance | 门面/封面 | 仅在类别接近等分且不超过 8 类时使用；差异悬殊改用条形图。 | `templates/glance-gallery.html · 搜索卡内标题 “How releases made us feel”` |
| G3 | Chunky Bars | Glance | 周报 dashboard | 快速排名最多 6 类；长标签改横向，并直接标值。 | `templates/glance-gallery.html · 搜索卡内标题 “Revenue by plan”` |
| G4 | Dot Waffle | Glance | 通用，饼图的默认替代 | 仅用于单时点且加总为 100% 的构成；类别多于 8 个改用条形图。 | `templates/glance-gallery.html · 搜索卡内标题 “Where sign-ups come from”` |
| G5 | Pictorial Bar | Glance | 对外故事页 | 一个图标必须代表固定真实数量；不要用装饰图标伪造密度。 | `templates/glance-gallery.html · 搜索卡内标题 “Trees planted, year by year”` |
| G6 | Circular Graph（小） | Glance | 快速示意 | 小网络不超过 12 节点；节点更多改 B1/O23。 | `templates/glance-gallery.html · 搜索卡内标题 “Who works with whom”` |
| G7 | Tree LR | Glance | 产品目录/架构页 | 层级控制在 2–3 层；层级深且需要占比时改 O26/O28。 | `templates/glance-gallery.html · 搜索卡内标题 “Everything the platform ships”` |
| G8 | Rainfall Dual Area | Glance | 增长复盘 | 两条序列只能表达同步或关联，不直接宣称因果。 | `templates/glance-gallery.html · 搜索卡内标题 “Campaigns rain down”` |
| G9 | Scatter Morph | Glance | 短视频/演示 | 适合演示同一实体集的多视角切换；监控页默认不用动画。 | `templates/glance-gallery.html · 搜索卡内标题 “One dataset, three views”` |
| G10 | Diverging Bar | Glance | 周报 dashboard | 突出零线并明确正负语义；绝对值比较不要伪装成差值。 | `templates/glance-gallery.html · 搜索卡内标题 “Where we gained, where we bled”` |
| G11 | Force Graph（小） | Glance | 快速示意，可拖 | 中心+卫星不超过 15 节点；需要逐节点查数改 B2/O23。 | `templates/glance-gallery.html · 搜索卡内标题 “Integrations, pulled into orbit”` |
| G12 | Stagger Wave | Glance | 短视频入场 | 用于 30–60 类整体分布和入场演示；精确比较改排序条形图。 | `templates/glance-gallery.html · 搜索卡内标题 “Fifty markets, one wave”` |
| G13 | Big Slice (Custom Pie) | Glance | 产品分析 | 角度与半径必须分别对应两个有意义变量；只有一个变量时降级。 | `templates/glance-gallery.html · 搜索卡内标题 “Big slice, deep engagement”` |
| G14 | Single Axis | Glance | 支持/运维周报 | 星期×小时负载适合周期模式；需要延迟 bucket 改 O9。 | `templates/glance-gallery.html · 搜索卡内标题 “Support load, day by day”` |
| G15 | Jitter Strip | Glance | SRE/工单分析 | 逐记录分布适合几十到几百点；点多时降透明度并标异常。 | `templates/glance-gallery.html · 搜索卡内标题 “Response times, spread out”` |
| G16 | Bar Race | Glance | 短视频 | 只用于排名随时间变化的演示；正式监控优先静态趋势和 TopN。 | `templates/glance-gallery.html · 搜索卡内标题 “Eight products race”` |
| G17 | Dynamic Stream | Glance | 直播/大屏 | 仅用于实时大屏；必须控制刷新频率和历史窗口。 | `templates/glance-gallery.html · 搜索卡内标题 “Concurrent users, streaming”` |
| G18 | Draw-in + Counter | Glance | 短视频/汇报开场 | 适合累计指标和大数开场；普通速率趋势改 O2。 | `templates/glance-gallery.html · 搜索卡内标题 “H1 revenue, drawn in one stroke”` |
| L1 | Launch Fan | Lupi Editorial | 年报/故事页 | 实体需同时具有开始时间与当前规模；没有时间维度不要硬套扇形。 | `templates/lupi-gallery.html · 搜索卡内标题 “Twelve features, fanned out”` |
| L2 | Dot Cascade | Lupi Editorial | 年报/故事页 | 每个点应对应真实单位；类目名称长时改 F5。 | `templates/lupi-gallery.html · 搜索卡内标题 “What breaks, stacked and ranked”` |
| L3 | Barcode Lollipop | Lupi Editorial | 年报/故事页（配文字栏） | 适合约 60–90 天密集日序列；短序列改 F2。 | `templates/lupi-gallery.html · 搜索卡内标题 “Ninety days as a barcode”` |
| L4 | Arc Matrix | Lupi Editorial | 轻量矩阵 | 矩阵不超过约 100 格；维度更多时使用筛选或热力图。 | `templates/lupi-gallery.html · 搜索卡内标题 “Eight products land in twelve cities”` |
| L5 | Radial Convergence | Lupi Editorial | 海报/封面 | 强调多记录向少数主题汇聚；需要逐条名单改 L12。 | `templates/lupi-gallery.html · 搜索卡内标题 “48 requests pull toward five themes”` |
| L6 | Cluster Field | Lupi Editorial | 海报/封面（认形不查数） | 只适合认结构的海报网络；需要查数、拖拽或影响分析改关系图。 | `templates/lupi-gallery.html · 搜索卡内标题 “The contributor field”` |
| L7 | Brand Spectrum | Lupi Editorial | 品牌调研报告 | 仅用于双极量表，两端都必须是合法语义；单极评分不要使用。 | `templates/lupi-gallery.html · 搜索卡内标题 “Where the brand sits”` |
| L8 | Dotty Matrix | Lupi Editorial | 封面/海报（装饰强） | 装饰性强，适合海报；需要精确比较改 F5/O11。 | `templates/lupi-gallery.html · 搜索卡内标题 “Four squads, stacked in space”` |
| L9 | Bubble Almanac | Lupi Editorial | 年报（带旁注/大事记） | 适合跨年份、状态和大事记的年鉴；数据薄时改 L4。 | `templates/lupi-gallery.html · 搜索卡内标题 “Eight years of tickets, one almanac”` |
| L10 | Radial Patchwork | Lupi Editorial | 年报/故事页 | 一天内事件时刻与规模叠加；事件过密时先聚合。 | `templates/lupi-gallery.html · 搜索卡内标题 “A quarter of deploys, overlaid”` |
| L11 | Trend Lineage | Lupi Editorial | 产品复盘 | 用于首发、暂停、重做、恢复等生命周期；普通连续趋势改折线。 | `templates/lupi-gallery.html · 搜索卡内标题 “Features rise, fall, come back”` |
| L12 | Type Colonnade | Lupi Editorial | 治理/审计报告 | 用于多对一归属且必须保留名单；只看整体形态改 L5。 | `templates/lupi-gallery.html · 搜索卡内标题 “Forty-four repos, ten owners”` |
| L13 | Hourglass Stream | Lupi Editorial | 年报/故事页 | 阶段必须有顺序且逐步流失；非漏斗流程不要使用。 | `templates/lupi-gallery.html · 搜索卡内标题 “The funnel, poured”` |
| L14 | Hundred Field | Lupi Editorial | 年报/故事页 | 构成必须合计约 100%，类别不超过 6；多选题改 L15。 | `templates/lupi-gallery.html · 搜索卡内标题 “A hundred of us, four minds”` |
| L15 | Ballot Tally | Lupi Editorial | 年报/故事页 | 每项是独立多选百分比，可合计超过 100%；不要误当构成图。 | `templates/lupi-gallery.html · 搜索卡内标题 “What they fear, tick by tick”` |
| F1 | Rung Bars | Lupi Basics | 年报/故事页 | 少类目纵向比较，类目不超过 8；中文长标签优先 F5。 | `templates/basics-gallery.html · 搜索卡内标题 “Revenue by plan, rung by rung”` |
| F2 | Hairline Line | Lupi Basics | 年报/故事页 | 适合不超过 30 天逐日读数；更长序列改 F3/L3。 | `templates/basics-gallery.html · 搜索卡内标题 “Thirty days of sign-ups”` |
| F3 | Hairline Area | Lupi Basics | 年报/故事页 | 适合 30–60 天整体趋势形态；不要用面积暗示不可加总的累计量。 | `templates/basics-gallery.html · 搜索卡内标题 “Concurrent users, filled with days”` |
| F4 | Tick Donut | Lupi Basics | 年报/故事页 | 仅用于不超过 6 类的 100% 构成；精确排名改条形图。 | `templates/basics-gallery.html · 搜索卡内标题 “Where the traffic comes from”` |
| F5 | Tick Rows | Lupi Basics | 年报/故事页 | 横向排名适合长标签；保持降序并写明一格代表什么。 | `templates/basics-gallery.html · 搜索卡内标题 “Six teams, shipped and counted”` |
| F6 | Paired Rungs | Lupi Basics | 年报/复盘 | 每类只有两组可比较值；系列更多改 O19。 | `templates/basics-gallery.html · 搜索卡内标题 “This year against last, plan by plan”` |
| F7 | Stacked Rungs | Lupi Basics | 年报/复盘 | 只堆叠可加总部分，系列不超过 3；百分位等不可堆叠。 | `templates/basics-gallery.html · 搜索卡内标题 “Where each region's revenue sits”` |
| F8 | Plumb Scatter | Lupi Basics | 产品分析 | 二维连续变量不超过约 20 点；相关不等于因果。 | `templates/basics-gallery.html · 搜索卡内标题 “Price against satisfaction”` |
| F9 | Rung Waterfall | Lupi Basics | 财务/复盘 | 增减项必须能解释最终总量；级数控制在 6 以内。 | `templates/basics-gallery.html · 搜索卡内标题 “From gross to net, step by step”` |
| F10 | Dot Heat | Lupi Basics | 支持/运维 | 小型星期×小时热力；大规模 bucket 或时序改 O9。 | `templates/basics-gallery.html · 搜索卡内标题 “When support gets loud”` |
| F11 | Tick Gauge | Lupi Basics | 汇报开场 | 只表示单个 0–100% 目标；没有真实上限时不要使用。 | `templates/basics-gallery.html · 搜索卡内标题 “How far to the quarter's goal”` |
| F12 | Dumbbell Queue | Lupi Basics | 年报/复盘 | 适合不超过 6 类的前后对比；重点是变化方向与距离。 | `templates/basics-gallery.html · 搜索卡内标题 “Onboarding, before and after”` |
| B1 | Circular | Interactive | 节点 >15 的关系数据 | 适合 15 个以上的环形关系网络；需要力导拖拽改 B2。 | `templates/big-circular.html` |
| B2 | Force | Interactive | 大网络要逐节点查 | 适合数十到约 180 节点的探索；超过规模先聚合并提供筛选。 | `templates/big-force.html` |
| B3 | Threads | Interactive | 多段流向要逐路径查 | 适合 100 条以上多阶段路径；路径需有一致阶段语义。 | `templates/big-threads.html` |
| O1 | Service Overview | 状态与告警 | 服务首页、值班总览、后端业务概览 | 首屏只保留可操作指标；异常按严重度排序；必须区分 0 与 NO DATA。 多组：指标卡不依赖颜色区分系列；同类指标统一单位和小数位。 | `templates/ops-gallery.html#chart-o1` |
| O2 | Rate Time Series | 折线图 | 请求量、吞吐、消费速率、写入速率 | Counter 先 rate/increase；默认不平滑；保留真实峰值。 多组：1–5 条线使用线型+符号+末端标签；超过 5 条改用 O17/O18。 | `templates/ops-gallery.html#chart-o2` |
| O3 | Error Rate Threshold | 状态与告警 | 5xx、失败率、超时率、丢弃率 | 阈值必须来自告警规则或 SLO；分子分母标签必须对齐。 多组：总错误率用粗实线，子类型最多 4 条并使用细线或虚线。 | `templates/ops-gallery.html#chart-o3` |
| O4 | Latency Percentiles | 折线图 | API、数据库、队列、任务执行延迟 | p99 最粗、p95 次之、p50 最细；同单位同轴；tooltip 按值排序。 多组：百分位使用粗细、灰阶深浅和线型；不要同时展开每个实例的全部百分位。 | `templates/ops-gallery.html#chart-o4` |
| O5 | Saturation & Capacity | 状态与告警 | CPU、内存、连接池、磁盘、线程池、队列 | 显示当前、峰值和剩余容量；容量未知时不要伪造 100% 上限。 多组：同资源多实例优先范围带或 TopN；不同单位拆面板。 | `templates/ops-gallery.html#chart-o5` |
| O6 | Range Band | 折线图 | 副本差异、延迟波动、分片不均、实例漂移 | 范围带低透明度，平均线清晰；tooltip 同时显示 min/avg/max。 多组：每个指标只保留一条范围带；多个指标使用 small multiples。 | `templates/ops-gallery.html#chart-o6` |
| O7 | SLO Burn Rate | 状态与告警 | SLO、错误预算、告警解释 | 短窗口与长窗口上下对齐；写明 SLO 目标、窗口和剩余预算。 多组：最多展示 2–4 个窗口；线型区分窗口，粗线、描边和文字突出告警状态。 | `templates/ops-gallery.html#chart-o7` |
| O8 | Event-Annotated Series | 折线图 | 发布关联、事故复盘、容量变更验证 | 事件用细竖线和短标签；默认只显示关键事件。 多组：主指标不超过 3 条；事件使用固定线型和文字，不与数据系列混淆。 | `templates/ops-gallery.html#chart-o8` |
| O9 | Latency / Traffic Heatmap | 分布 | 延迟分布、请求高峰、队列等待、星期×小时负载 | 灰阶与点面积按数量或密度；零值与无数据不同显示；bucket 单位清楚。 多组：不同指标拆为多个热力图，不在一个色阶混合不同口径。 | `templates/ops-gallery.html#chart-o9` |
| O10 | State Timeline | 状态与告警 | Pod 状态、任务阶段、实例健康、Leader 变更 | 状态灰阶固定且配文字；按异常持续时间或最近异常排序。 多组：行数超过 30 时按服务、命名空间或状态筛选。 | `templates/ops-gallery.html#chart-o10` |
| O11 | Top N Horizontal Bars | 柱状图 | Top 接口、错误码、慢 SQL、租户、实例 | 保留 Other 或标注覆盖率；长标签横向；显示值与单位。 多组：多组对比不超过 3 组；更多组改用 O19 或筛选器。 | `templates/ops-gallery.html#chart-o11` |
| O12 | Stacked Breakdown | 柱状图 | 状态码构成、队列来源、流量来源、错误类型 | 总量用普通堆叠，比例用 100% 堆叠；系列顺序稳定。 多组：最多 6 个组成系列；小项合并 Other；图例可点击过滤。 | `templates/ops-gallery.html#chart-o12` |
| O13 | Histogram | 分布 | 延迟、大小、耗时、批量大小分布 | bucket 边界有业务含义；长尾用对数轴时必须明确标注。 多组：不同环境或版本最多 3 组并排；更多组使用 small multiples。 | `templates/ops-gallery.html#chart-o13` |
| O14 | Correlation Scatter | 分布 | CPU 与延迟、QPS 与错误率、数据量与耗时 | 点大小只编码第三个有意义指标；异常点显示名称；相关不等于因果。 多组：分组不超过 6 个，符号+实心空心双编码；点多时使用透明度或采样。 | `templates/ops-gallery.html#chart-o14` |
| O15 | Status Table | 明细 | 实例清单、任务清单、租户健康、告警明细 | 异常置顶；列值带单位；支持跳转日志/Trace；更新时间必显。 多组：通过列而非颜色承载多指标；状态列使用灰阶、边框和文字。 | `templates/ops-gallery.html#chart-o15` |
| O16 | Service Dependency Graph | 关系图 | 服务依赖、调用拓扑、故障影响面 | 节点按层或域分组；边宽表示流量，外环和加粗边表示异常；默认聚焦异常邻域。 多组：形状表示角色，描边/外圈表示状态。 | `templates/ops-gallery.html#chart-o16` |
| O17 | Multi-Series Line | 折线图 | 多实例 QPS、多区域延迟、多版本资源趋势 | 线型、符号、实心空心三重编码；末端直接标注；超过 8 条改小倍图。 多组：1–5 条直接叠加；6–8 条默认只选 Top5；超过 8 条改 O18。 | `templates/ops-gallery.html#chart-o17` |
| O18 | Small Multiples Line | 折线图 | 十几个 Pod、地区、队列或租户趋势对比 | 共享时间范围和 Y 轴尺度；异常面板排前；每格只保留一条主线。 多组：适合 6–24 个系列；支持分页或变量筛选。 | `templates/ops-gallery.html#chart-o18` |
| O19 | Grouped Bar | 柱状图 | 版本对比、区域对比、预算与实际、读写吞吐 | 系列顺序固定；组间距大于组内距；标签长时改横向。 多组：最多 4 组；实心/空心+边框/纹理区分；超过 4 组改 small multiples。 | `templates/ops-gallery.html#chart-o19` |
| O20 | Diverging Bar | 柱状图 | 环比变化、版本回归、容量增减、预算偏差 | 零线突出；正负方向标签明确；按绝对值或业务优先级排序。 多组：通常只展示一个差值系列；多基线对比拆图。 | `templates/ops-gallery.html#chart-o20` |
| O21 | Multi-Entity Radar | 雷达图 | 服务健康画像、版本能力对比、集群综合评分 | 每个维度写清 max 和方向；填充低透明；轮廓线和节点符号可辨。 多组：最多 3 个实体；符号+实虚线+实心空心区分；更多实体改 small multiples。 | `templates/ops-gallery.html#chart-o21` |
| O22 | Baseline Radar | 雷达图 | 容量健康检查、版本验收、服务基线偏离 | 目标轮廓用虚线和极低填充；当前值用实线；突出低于基线的维度。 多组：通常只有当前与目标两组，避免加入大量历史版本。 | `templates/ops-gallery.html#chart-o22` |
| O23 | Force Relationship Graph | 关系图 | 服务依赖探索、组件关联、告警共现、调用关系 | 使用确定性布局；节点大小表示权重；形状表示角色；标签只显示核心节点。 多组：形状区分角色，大小区分权重，边型区分关系类型。 | `templates/ops-gallery.html#chart-o23` |
| O24 | Layered Dependency Graph | 关系图 | 请求链路、数据管道、部署拓扑、故障传播 | 固定从左到右或从上到下；边箭头表示方向；减少跨层交叉。 多组：节点位置与形状表示层，状态通过描边；主链路加粗，其余边降透明。 | `templates/ops-gallery.html#chart-o24` |
| O25 | Resource Treemap | 矩形树图 | 存储占用、租户成本、表大小、服务资源份额 | 面积只编码一个可加总值；一级分类使用黑/纸反相；异常使用加粗边框。 多组：标签优先显示 Top 叶子；小块隐藏标签并保留 tooltip；保留 Other。 | `templates/ops-gallery.html#chart-o25` |
| O26 | Hierarchical Treemap | 矩形树图 | 集群→命名空间→服务→Pod、数据库→Schema→表 | 每层边距和标题层级不同；支持钻取；默认展开到最有信息的一层。 多组：一级分类使用黑/纸反相，子节点只改变灰阶明度。 | `templates/ops-gallery.html#chart-o26` |
| O27 | Hierarchy Sunburst | 旭日图 | 流量路径占比、错误分类树、组织资源构成 | 中心到外圈保持层级一致；一级分支保持稳定黑/纸反相；标签沿扇区排布。 多组：一级分支超过 6 个时合并小项；外圈小扇区只在 tooltip 显示。 | `templates/ops-gallery.html#chart-o27` |
| O28 | Drill-down Sunburst | 旭日图 | 请求来源→接口→状态码、业务→服务→错误原因 | 原生 SVG 示例保留层级 tooltip；交付交互版时用原生 click 绑定聚焦节点与返回根节点。 多组：默认只显示 3 层，深入后重新分配空间；保留返回根节点入口。 | `templates/ops-gallery.html#chart-o28` |

## 统一选择原则

1. 后端、SRE、Grafana、Prometheus、日志与 Trace：优先 O1–O28。
2. 年报、论文、公众号和数据故事：优先 L1–L15，再检查 F1–F12。
3. 周报、汇报和三秒快读：优先 G1–G18。
4. 大型网络和多阶段路径：使用 B1–B3 或 O23–O24。
5. 多系列超过 8 条，不继续叠加，改 small multiples、TopN、筛选或聚合。
