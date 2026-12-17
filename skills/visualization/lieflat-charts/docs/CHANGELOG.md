# Changelog

## 2.1.0-native-ops · 2026-08-02

- 采用方案 A：原 48 张模板和原有实现保持不变。
- 将新增 O1–O28 从 ECharts 重构为纯 SVG / HTML / 原生 JavaScript。
- 新增 `templates/ops-native.js`，移除新增部分的 `ops-options.js` 与 `ops-tokens.js`。
- Ops Gallery 不再加载任何远程脚本、图表库或 Canvas。
- Ops 视觉改为原 Lieflat 米白纸面、黑灰发丝线、编辑式标题和来源。
- 多系列改用线型、符号、实心/空心、灰阶、纹理、边框和直接标签区分。
- 重做 `preview-ops-01.png` 至 `preview-ops-03.png`，统一为 1600 × 920。
- 更新 Skill、目录、统一指南、迁移文档、manifest 和校验脚本。

## 2.0.0-enhanced · 2026-08-02

- 完整保留原有 48 张 Lieflat 模板。
- 首次新增 O1–O28 后端监控模板。
