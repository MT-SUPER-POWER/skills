# Ops Native 迁移说明

## 1. 保持不变

- 原始 48 张 Editorial、Basics、Glance 和 Interactive 模板完整保留。
- 原模板已有的 Chart.js / ECharts 依赖不在方案 A 的改造范围内。
- O1–O28 的编号、数据契约、使用场景和 Grafana 映射保持不变。

## 2. 新增部分的实现变化

| 2.0 增强版 | 2.1 Native Ops |
|---|---|
| Ops 使用 ECharts option | Ops 使用 `templates/ops-native.js` 原生 SVG/HTML renderer |
| 独立彩色 Dashboard 风格 | 复用原 Lieflat 米白纸面与黑灰发丝线 |
| 多系列主要靠分类色 | 线型、符号、实心/空心、灰阶、边框和直接标签 |
| 需要外部运行时 | O1–O28 双击 HTML 即可离线运行 |
| Preview 尺寸不统一 | Preview 统一为 1600 × 920 |

## 3. 代码迁移

旧引用：

```html
<script src="ops-options.js"></script>
```

新引用：

```html
<script src="ops-native.js"></script>
```

通过 `LieflatOpsNative.examples` 获取 O1–O28 的数据配置，并调用：

```js
LieflatOpsNative.renderExample(example, hostElement);
```

## 4. 多系列降级

- 2–5 条：同图，固定线型 + 符号 + 实心/空心。
- 6–8 条：首屏保留 Top5。
- 9–24 条：O18 small multiples。
- 25–80 个实体：TopN、聚合或异常邻域。
- 超过 80：使用专用分析工具。
