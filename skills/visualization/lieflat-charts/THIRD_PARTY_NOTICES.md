# 第三方依赖说明

Lieflat Charts Enhanced 的部分模板会加载以下第三方项目。它们不受本仓库的 PolyForm Noncommercial License 约束，分别遵循自己的许可证。

| 项目 | 固定版本 | 用途 | 许可证 |
|---|---:|---|---|
| [Chart.js](https://github.com/chartjs/Chart.js) | 4.5.1 | Glance 中 G1/G3 等 Canvas 图表 | MIT License |
| [Apache ECharts](https://github.com/apache/echarts) | 6.1.0 | 原有 Glance 与 Interactive 图表 | Apache License 2.0 |
| [Inter](https://github.com/rsms/inter) | 在线字体 | 页面字体 | SIL Open Font License 1.1 |

模板优先加载 `vendor/` 下的本地运行时，文件不存在时回退到固定版本 jsDelivr CDN。运行：

```bash
node scripts/fetch-vendor.mjs
```

可以下载 ECharts 和 Chart.js 的浏览器运行时。分发本地运行时或其他第三方文件时，请同时保留对应项目要求的许可证和版权声明。


## Ops Native

新增 O1–O28 使用项目内原生 SVG/HTML/JavaScript，不依赖第三方图表库。
