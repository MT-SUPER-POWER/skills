# Lieflat Ops Charts · 监控图表目录

本目录以“后端运行状态能否快速判断”为主键，而不是以视觉风格为主键。

## 正式模板 · 28 张

| 编号 | 名称 | 图表族 | 数据契约 | 最适用场景 | Grafana / 实现思路 |
|---|---|---|---|---|---|
| O1 | Service Overview | 状态与告警 | 4–8 个当前值；包含单位、状态、趋势和更新时间 | 服务首页、值班总览、后端业务概览 | Stat / Status overview |
| O2 | Rate Time Series | 折线图 | 单个或少量随时间变化的速率，如 req/s、rows/s、bytes/s | 请求量、吞吐、消费速率、写入速率 | Time series |
| O3 | Error Rate Threshold | 状态与告警 | 0–100% 时间序列，带 warning/critical 阈值 | 5xx、失败率、超时率、丢弃率 | Time series + thresholds |
| O4 | Latency Percentiles | 折线图 | 同一时间轴上的 p50/p95/p99 | API、数据库、队列、任务执行延迟 | Time series |
| O5 | Saturation & Capacity | 状态与告警 | 使用率、队列深度、连接数或资源值，并带容量线 | CPU、内存、连接池、磁盘、线程池、队列 | Time series / Gauge |
| O6 | Range Band | 折线图 | 每个时间点 min/max，可选平均值 | 副本差异、延迟波动、分片不均、实例漂移 | Time series range band |
| O7 | SLO Burn Rate | 状态与告警 | 错误预算燃烧率，包含 1×、2×、14.4× 等阈值 | SLO、错误预算、告警解释 | Time series + thresholds |
| O8 | Event-Annotated Series | 折线图 | 时间序列叠加发布、扩容、故障、配置变更事件 | 发布关联、事故复盘、容量变更验证 | Time series + annotations |
| O9 | Latency / Traffic Heatmap | 分布 | 时间 × bucket/小时 × 数量或密度 | 延迟分布、请求高峰、队列等待、星期×小时负载 | Heatmap |
| O10 | State Timeline | 状态与告警 | 实体 × 时间 × 离散状态 | Pod 状态、任务阶段、实例健康、Leader 变更 | State timeline / Status history |
| O11 | Top N Horizontal Bars | 柱状图 | 分类 + 当前值，默认降序 | Top 接口、错误码、慢 SQL、租户、实例 | Bar gauge / Bar chart |
| O12 | Stacked Breakdown | 柱状图 | 时间/分类 × 可加总组成部分 | 状态码构成、队列来源、流量来源、错误类型 | Stacked time series / bars |
| O13 | Histogram | 分布 | 数值 bucket + count | 延迟、大小、耗时、批量大小分布 | Histogram |
| O14 | Correlation Scatter | 分布 | 每条记录两个连续变量，可带实体和分组 | CPU 与延迟、QPS 与错误率、数据量与耗时 | XY chart / Scatter |
| O15 | Status Table | 明细 | 多行实体 + 状态 + 关键值 + 更新时间 | 实例清单、任务清单、租户健康、告警明细 | Table |
| O16 | Service Dependency Graph | 关系图 | 节点、调用边、状态、流量或延迟 | 服务依赖、调用拓扑、故障影响面 | Node graph |
| O17 | Multi-Series Line | 折线图 | 同单位、同时间轴的 2–8 条时序系列 | 多实例 QPS、多区域延迟、多版本资源趋势 | Time series + legend table |
| O18 | Small Multiples Line | 折线图 | 多个同口径实体，每个实体一张共享尺度的小折线图 | 十几个 Pod、地区、队列或租户趋势对比 | Repeated panels / Small multiples |
| O19 | Grouped Bar | 柱状图 | 分类 × 2–4 个可直接比较系列 | 版本对比、区域对比、预算与实际、读写吞吐 | Bar chart grouped |
| O20 | Diverging Bar | 柱状图 | 分类 + 正负变化值或相对基线偏差 | 环比变化、版本回归、容量增减、预算偏差 | Bar chart diverging |
| O21 | Multi-Entity Radar | 雷达图 | 2–3 个实体 × 5–8 个同方向归一化维度 | 服务健康画像、版本能力对比、集群综合评分 | 原生 SVG 雷达图 |
| O22 | Baseline Radar | 雷达图 | 当前值与 SLO/基线/目标值在 5–8 个维度上的对比 | 容量健康检查、版本验收、服务基线偏离 | 原生 SVG 雷达图 |
| O23 | Force Relationship Graph | 关系图 | 10–80 个节点、关系边、类别、权重和状态 | 服务依赖探索、组件关联、告警共现、调用关系 | 原生 SVG 关系图 |
| O24 | Layered Dependency Graph | 关系图 | 具有入口→服务→存储等明确层级的有向依赖 | 请求链路、数据管道、部署拓扑、故障传播 | Node graph / Flow panel |
| O25 | Resource Treemap | 矩形树图 | 层级分类 + 叶子数值；面积表示资源或成本 | 存储占用、租户成本、表大小、服务资源份额 | 原生 SVG 矩形树图 |
| O26 | Hierarchical Treemap | 矩形树图 | 2–4 层层级 + 可加总数值 + 可选状态 | 集群→命名空间→服务→Pod、数据库→Schema→表 | Treemap drill-down |
| O27 | Hierarchy Sunburst | 旭日图 | 2–4 层层级 + 数量/流量/成本等可加总值 | 流量路径占比、错误分类树、组织资源构成 | 原生 SVG 旭日图 |
| O28 | Drill-down Sunburst | 旭日图 | 可点击聚焦的层级流向数据，支持祖先/后代高亮 | 请求来源→接口→状态码、业务→服务→错误原因 | 原生 SVG + JS drill-down |

## 多组数据统一降级规则

| 系列或实体数量 | 默认处理 |
|---:|---|
| 1 | 不显示冗余图例，标题或轴单位说明指标 |
| 2–5 | 同图展示，线型 + 符号/实心空心/边框双重编码 |
| 6–8 | 默认选中 Top 5；图例滚动；允许点击隔离 |
| 9–24 | small multiples、分页或变量筛选 |
| 25–80 | 聚合、TopN + Other、关系图聚焦异常邻域 |
| >80 | 必须先聚合或使用专用分析工具，禁止一次性铺满 |

## 状态与告警


### O1 · Service Overview

- **数据契约**：4–8 个当前值；包含单位、状态、趋势和更新时间
- **适用场景**：服务首页、值班总览、后端业务概览
- **多组数据策略**：指标卡不依赖颜色区分系列；同类指标统一单位和小数位。
- **使用建议**：首屏只保留可操作指标；异常按严重度排序；必须区分 0 与 NO DATA。
- **不建议使用**：不要把十几个指标挤成一行，也不要用仪表盘替代全部状态卡。
- **Grafana / 实现映射**：Stat / Status overview
- **示例**：打开 `templates/ops-gallery.html`，定位 `O1`；对应配置在 `templates/ops-native.js`。

### O3 · Error Rate Threshold

- **数据契约**：0–100% 时间序列，带 warning/critical 阈值
- **适用场景**：5xx、失败率、超时率、丢弃率
- **多组数据策略**：总错误率用粗实线，子类型最多 4 条并使用细线或虚线。
- **使用建议**：阈值必须来自告警规则或 SLO；分子分母标签必须对齐。
- **不建议使用**：不要只画错误数量而不除以总量。
- **Grafana / 实现映射**：Time series + thresholds
- **示例**：打开 `templates/ops-gallery.html`，定位 `O3`；对应配置在 `templates/ops-native.js`。

### O5 · Saturation & Capacity

- **数据契约**：使用率、队列深度、连接数或资源值，并带容量线
- **适用场景**：CPU、内存、连接池、磁盘、线程池、队列
- **多组数据策略**：同资源多实例优先范围带或 TopN；不同单位拆面板。
- **使用建议**：显示当前、峰值和剩余容量；容量未知时不要伪造 100% 上限。
- **不建议使用**：不要在同一轴混合 CPU%、GiB 和连接数。
- **Grafana / 实现映射**：Time series / Gauge
- **示例**：打开 `templates/ops-gallery.html`，定位 `O5`；对应配置在 `templates/ops-native.js`。

### O7 · SLO Burn Rate

- **数据契约**：错误预算燃烧率，包含 1×、2×、14.4× 等阈值
- **适用场景**：SLO、错误预算、告警解释
- **多组数据策略**：最多展示 2–4 个窗口；线型区分窗口，粗线、描边和文字突出告警状态。
- **使用建议**：短窗口与长窗口上下对齐；写明 SLO 目标、窗口和剩余预算。
- **不建议使用**：没有定义 SLO 窗口和目标时不要使用。
- **Grafana / 实现映射**：Time series + thresholds
- **示例**：打开 `templates/ops-gallery.html`，定位 `O7`；对应配置在 `templates/ops-native.js`。

### O10 · State Timeline

- **数据契约**：实体 × 时间 × 离散状态
- **适用场景**：Pod 状态、任务阶段、实例健康、Leader 变更
- **多组数据策略**：行数超过 30 时按服务、命名空间或状态筛选。
- **使用建议**：状态灰阶固定且配文字；按异常持续时间或最近异常排序。
- **不建议使用**：连续数值趋势不适用。
- **Grafana / 实现映射**：State timeline / Status history
- **示例**：打开 `templates/ops-gallery.html`，定位 `O10`；对应配置在 `templates/ops-native.js`。

## 折线图


### O2 · Rate Time Series

- **数据契约**：单个或少量随时间变化的速率，如 req/s、rows/s、bytes/s
- **适用场景**：请求量、吞吐、消费速率、写入速率
- **多组数据策略**：1–5 条线使用线型+符号+末端标签；超过 5 条改用 O17/O18。
- **使用建议**：Counter 先 rate/increase；默认不平滑；保留真实峰值。
- **不建议使用**：不要直接展示原始累计 counter。
- **Grafana / 实现映射**：Time series
- **示例**：打开 `templates/ops-gallery.html`，定位 `O2`；对应配置在 `templates/ops-native.js`。

### O4 · Latency Percentiles

- **数据契约**：同一时间轴上的 p50/p95/p99
- **适用场景**：API、数据库、队列、任务执行延迟
- **多组数据策略**：百分位使用同色系不同深浅和线型；不要同时展开每个实例的全部百分位。
- **使用建议**：p99 最粗、p95 次之、p50 最细；同单位同轴；tooltip 按值排序。
- **不建议使用**：不要跨实例直接平均百分位。
- **Grafana / 实现映射**：Time series
- **示例**：打开 `templates/ops-gallery.html`，定位 `O4`；对应配置在 `templates/ops-native.js`。

### O6 · Range Band

- **数据契约**：每个时间点 min/max，可选平均值
- **适用场景**：副本差异、延迟波动、分片不均、实例漂移
- **多组数据策略**：每个指标只保留一条范围带；多个指标使用 small multiples。
- **使用建议**：范围带低透明度，平均线清晰；tooltip 同时显示 min/avg/max。
- **不建议使用**：只关心单值趋势时不要使用范围带。
- **Grafana / 实现映射**：Time series range band
- **示例**：打开 `templates/ops-gallery.html`，定位 `O6`；对应配置在 `templates/ops-native.js`。

### O8 · Event-Annotated Series

- **数据契约**：时间序列叠加发布、扩容、故障、配置变更事件
- **适用场景**：发布关联、事故复盘、容量变更验证
- **多组数据策略**：主指标不超过 3 条；事件使用固定线型和文字标签，不与数据线混淆。
- **使用建议**：事件用细竖线和短标签；默认只显示关键事件。
- **不建议使用**：事件时间不可靠或过密时先聚合。
- **Grafana / 实现映射**：Time series + annotations
- **示例**：打开 `templates/ops-gallery.html`，定位 `O8`；对应配置在 `templates/ops-native.js`。

### O17 · Multi-Series Line

- **数据契约**：同单位、同时间轴的 2–8 条时序系列
- **适用场景**：多实例 QPS、多区域延迟、多版本资源趋势
- **多组数据策略**：1–5 条直接叠加；6–8 条默认只选 Top5；超过 8 条改 O18。
- **使用建议**：线型、符号、实心空心三重编码；末端直接标注；超过 8 条改 small multiples。
- **不建议使用**：不同单位或尺度差异过大的指标不要共轴。
- **Grafana / 实现映射**：Time series + legend table
- **示例**：打开 `templates/ops-gallery.html`，定位 `O17`；对应配置在 `templates/ops-native.js`。

### O18 · Small Multiples Line

- **数据契约**：多个同口径实体，每个实体一张共享尺度的小折线图
- **适用场景**：十几个 Pod、地区、队列或租户趋势对比
- **多组数据策略**：适合 6–24 个系列；支持分页或变量筛选。
- **使用建议**：共享时间范围和 Y 轴尺度；异常面板排前；每格只保留一条主线。
- **不建议使用**：实体量级差异极大时需提供归一化视图或独立尺度说明。
- **Grafana / 实现映射**：Repeated panels / Small multiples
- **示例**：打开 `templates/ops-gallery.html`，定位 `O18`；对应配置在 `templates/ops-native.js`。

## 柱状图


### O11 · Top N Horizontal Bars

- **数据契约**：分类 + 当前值，默认降序
- **适用场景**：Top 接口、错误码、慢 SQL、租户、实例
- **多组数据策略**：多组对比不超过 3 组；更多组改用 O19 或筛选器。
- **使用建议**：保留 Other 或标注覆盖率；长标签横向；显示值与单位。
- **不建议使用**：类别超过 20 且无筛选时不要全部展示。
- **Grafana / 实现映射**：Bar gauge / Bar chart
- **示例**：打开 `templates/ops-gallery.html`，定位 `O11`；对应配置在 `templates/ops-native.js`。

### O12 · Stacked Breakdown

- **数据契约**：时间/分类 × 可加总组成部分
- **适用场景**：状态码构成、队列来源、流量来源、错误类型
- **多组数据策略**：最多 6 个组成系列；小项合并 Other；图例可点击过滤。
- **使用建议**：总量用普通堆叠，比例用 100% 堆叠；系列顺序稳定。
- **不建议使用**：不可加总数据不能堆叠。
- **Grafana / 实现映射**：Stacked time series / bars
- **示例**：打开 `templates/ops-gallery.html`，定位 `O12`；对应配置在 `templates/ops-native.js`。

### O19 · Grouped Bar

- **数据契约**：分类 × 2–4 个可直接比较系列
- **适用场景**：版本对比、区域对比、预算与实际、读写吞吐
- **多组数据策略**：最多 4 组；实心/空心+边框/纹理区分；超过 4 组改 small multiples。
- **使用建议**：系列顺序固定；组间距大于组内距；标签长时改横向。
- **不建议使用**：时间连续趋势优先折线图。
- **Grafana / 实现映射**：Bar chart grouped
- **示例**：打开 `templates/ops-gallery.html`，定位 `O19`；对应配置在 `templates/ops-native.js`。

### O20 · Diverging Bar

- **数据契约**：分类 + 正负变化值或相对基线偏差
- **适用场景**：环比变化、版本回归、容量增减、预算偏差
- **多组数据策略**：通常只展示一个差值系列；多基线对比拆图。
- **使用建议**：零线突出；正负方向标签明确；按绝对值或业务优先级排序。
- **不建议使用**：原始绝对值不应伪装成差值。
- **Grafana / 实现映射**：Bar chart diverging
- **示例**：打开 `templates/ops-gallery.html`，定位 `O20`；对应配置在 `templates/ops-native.js`。

## 分布


### O9 · Latency / Traffic Heatmap

- **数据契约**：时间 × bucket/小时 × 数量或密度
- **适用场景**：延迟分布、请求高峰、队列等待、星期×小时负载
- **多组数据策略**：不同指标拆为多个热力图，不在一个色阶混合不同口径。
- **使用建议**：色阶按数量或密度；零值与无数据不同显示；bucket 单位清楚。
- **不建议使用**：类别很少且需要精确读数时改柱状图。
- **Grafana / 实现映射**：Heatmap
- **示例**：打开 `templates/ops-gallery.html`，定位 `O9`；对应配置在 `templates/ops-native.js`。

### O13 · Histogram

- **数据契约**：数值 bucket + count
- **适用场景**：延迟、大小、耗时、批量大小分布
- **多组数据策略**：不同环境或版本最多 3 组并排；更多组使用 small multiples。
- **使用建议**：bucket 边界有业务含义；长尾用对数轴时必须明确标注。
- **不建议使用**：只有聚合平均值时无法生成真实直方图。
- **Grafana / 实现映射**：Histogram
- **示例**：打开 `templates/ops-gallery.html`，定位 `O13`；对应配置在 `templates/ops-native.js`。

### O14 · Correlation Scatter

- **数据契约**：每条记录两个连续变量，可带实体和分组
- **适用场景**：CPU 与延迟、QPS 与错误率、数据量与耗时
- **多组数据策略**：分组不超过 6 个，符号+实心空心双编码；点多时使用透明度或采样。
- **使用建议**：点大小只编码第三个有意义指标；异常点显示名称；相关不等于因果。
- **不建议使用**：不要用散点图证明因果关系。
- **Grafana / 实现映射**：XY chart / Scatter
- **示例**：打开 `templates/ops-gallery.html`，定位 `O14`；对应配置在 `templates/ops-native.js`。

## 明细


### O15 · Status Table

- **数据契约**：多行实体 + 状态 + 关键值 + 更新时间
- **适用场景**：实例清单、任务清单、租户健康、告警明细
- **多组数据策略**：通过列而非颜色承载多指标；状态列使用灰阶、边框和文字。
- **使用建议**：异常置顶；列值带单位；支持跳转日志/Trace；更新时间必显。
- **不建议使用**：只看总体趋势时不要用表格替代图表。
- **Grafana / 实现映射**：Table
- **示例**：打开 `templates/ops-gallery.html`，定位 `O15`；对应配置在 `templates/ops-native.js`。

## 雷达图


### O21 · Multi-Entity Radar

- **数据契约**：2–3 个实体 × 5–8 个同方向归一化维度
- **适用场景**：服务健康画像、版本能力对比、集群综合评分
- **多组数据策略**：最多 3 个实体；符号+实虚线+实心空心区分；更多实体改 small multiples。
- **使用建议**：每个维度写清 max 和方向；填充低透明；轮廓线和节点符号可辨。
- **不建议使用**：量纲未归一、维度方向混乱或维度超过 10 时禁用。
- **Grafana / 实现映射**：原生 SVG 雷达图
- **示例**：打开 `templates/ops-gallery.html`，定位 `O21`；对应配置在 `templates/ops-native.js`。

### O22 · Baseline Radar

- **数据契约**：当前值与 SLO/基线/目标值在 5–8 个维度上的对比
- **适用场景**：容量健康检查、版本验收、服务基线偏离
- **多组数据策略**：通常只有当前与目标两组，避免加入大量历史版本。
- **使用建议**：目标轮廓用虚线和极低填充；当前值用实线；突出低于基线的维度。
- **不建议使用**：目标不是统一量纲或越高不一定越好时先转换分数。
- **Grafana / 实现映射**：原生 SVG 雷达图
- **示例**：打开 `templates/ops-gallery.html`，定位 `O22`；对应配置在 `templates/ops-native.js`。

## 关系图


### O16 · Service Dependency Graph

- **数据契约**：节点、调用边、状态、流量或延迟
- **适用场景**：服务依赖、调用拓扑、故障影响面
- **多组数据策略**：形状表示角色，描边/外圈表示状态，避免单一通道多义。
- **使用建议**：节点按层或域分组；边宽表示流量，边色只表示异常；默认聚焦异常邻域。
- **不建议使用**：节点很多但没有筛选、聚合或聚焦机制时不要直接铺开。
- **Grafana / 实现映射**：Node graph
- **示例**：打开 `templates/ops-gallery.html`，定位 `O16`；对应配置在 `templates/ops-native.js`。

### O23 · Force Relationship Graph

- **数据契约**：10–80 个节点、关系边、类别、权重和状态
- **适用场景**：服务依赖探索、组件关联、告警共现、调用关系
- **多组数据策略**：形状区分角色，大小区分权重，边型区分关系类型。
- **使用建议**：启用 roam、拖拽和邻接聚焦；节点大小表示权重；标签只显示核心节点。
- **不建议使用**：超过 80 个节点先聚合；超过 200 个节点改专用图分析工具。
- **Grafana / 实现映射**：原生 SVG 关系图
- **示例**：打开 `templates/ops-gallery.html`，定位 `O23`；对应配置在 `templates/ops-native.js`。

### O24 · Layered Dependency Graph

- **数据契约**：具有入口→服务→存储等明确层级的有向依赖
- **适用场景**：请求链路、数据管道、部署拓扑、故障传播
- **多组数据策略**：节点位置与形状表示层级，状态通过描边；主链路加粗，其余边降透明。
- **使用建议**：固定从左到右或从上到下；边箭头表示方向；减少跨层交叉。
- **不建议使用**：无明确层级且连接高度交叉时改 O23。
- **Grafana / 实现映射**：Node graph / Flow panel
- **示例**：打开 `templates/ops-gallery.html`，定位 `O24`；对应配置在 `templates/ops-native.js`。

## 矩形树图


### O25 · Resource Treemap

- **数据契约**：层级分类 + 叶子数值；面积表示资源或成本
- **适用场景**：存储占用、租户成本、表大小、服务资源份额
- **多组数据策略**：标签优先显示 Top 叶子；小块隐藏标签并保留 tooltip；保留 Other。
- **使用建议**：面积只编码一个可加总值；一级分类使用黑/纸反相；异常使用加粗边框。
- **不建议使用**：需要精确比较相近数值时改排序柱状图。
- **Grafana / 实现映射**：原生 SVG 矩形树图
- **示例**：打开 `templates/ops-gallery.html`，定位 `O25`；对应配置在 `templates/ops-native.js`。

### O26 · Hierarchical Treemap

- **数据契约**：2–4 层层级 + 可加总数值 + 可选状态
- **适用场景**：集群→命名空间→服务→Pod、数据库→Schema→表
- **多组数据策略**：一级分类使用黑/纸反相，子节点只改变灰阶明度。
- **使用建议**：每层边距和标题层级不同；支持钻取；默认展开到最有信息的一层。
- **不建议使用**：层级超过 4 层或父子值不可加总时不适用。
- **Grafana / 实现映射**：Treemap drill-down
- **示例**：打开 `templates/ops-gallery.html`，定位 `O26`；对应配置在 `templates/ops-native.js`。

## 旭日图


### O27 · Hierarchy Sunburst

- **数据契约**：2–4 层层级 + 数量/流量/成本等可加总值
- **适用场景**：流量路径占比、错误分类树、组织资源构成
- **多组数据策略**：一级分支超过 6 个时合并小项；外圈小扇区只在 tooltip 显示。
- **使用建议**：中心到外圈保持层级一致；一级分支保持稳定黑/纸反相；标签沿扇区排布。
- **不建议使用**：需要精确比较叶子大小时改 Treemap 或柱状图。
- **Grafana / 实现映射**：原生 SVG 旭日图
- **示例**：打开 `templates/ops-gallery.html`，定位 `O27`；对应配置在 `templates/ops-native.js`。

### O28 · Drill-down Sunburst

- **数据契约**：可点击聚焦的层级流向数据，支持祖先/后代高亮
- **适用场景**：请求来源→接口→状态码、业务→服务→错误原因
- **多组数据策略**：默认只显示 3 层，深入后重新分配空间；保留返回根节点入口。
- **使用建议**：开启 clickRootToNode；面包屑显示位置；hover 同时聚焦祖先和后代。
- **不建议使用**：层级语义不稳定或大量跨层关系时改关系图/Sankey。
- **Grafana / 实现映射**：原生 SVG + JS drill-down
- **示例**：打开 `templates/ops-gallery.html`，定位 `O28`；对应配置在 `templates/ops-native.js`。

## 快速选型

| 问题 | 首选 |
|---|---|
| 服务是否健康 | O1 |
| 流量何时变化 | O2 |
| 错误率是否越线 | O3 |
| 是否存在尾延迟 | O4 + O13 |
| 是否接近容量上限 | O5 |
| 多副本是否不均衡 | O6 |
| 是否快速消耗错误预算 | O7 |
| 是否与发布相关 | O8 |
| 高延迟集中在哪些 bucket | O9 |
| 哪些实例状态抖动 | O10 |
| 哪些接口/错误码贡献最大 | O11 |
| 总量由哪些部分组成 | O12 |
| 请求耗时分布 | O13 |
| 负载与延迟是否同步 | O14 |
| 哪些实例需要处理 | O15 |
| 故障影响哪些下游 | O16 / O24 |
| 2–8 条同单位时序对比 | O17 |
| 十几个实例趋势同时看 | O18 |
| 2–4 组分类值比较 | O19 |
| 相对基线变好或变差 | O20 |
| 多维健康画像 | O21 / O22 |
| 中等规模关系探索 | O23 |
| 资源和成本占用 | O25 / O26 |
| 层级构成与路径占比 | O27 / O28 |
