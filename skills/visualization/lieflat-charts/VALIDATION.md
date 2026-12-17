# Validation Report

版本：`2.1.0-native-ops`  
日期：2026-08-02

## 结论

- 统一模板数：76
- Ops Native 示例：28
- Ops O1–O28 不包含 ECharts、Chart.js、Canvas 或远程脚本依赖
- 28 个 renderer 已在最小 DOM 模拟环境逐一执行
- Preview 统一为 1600 × 920
- 原始模板/资源字节级保留：21/21
- 原包文件路径缺失：0

## 自动校验

```text
检查通过：76 张模板，28 个 Ops Native 示例，9 个 HTML。
Ops O1–O28：纯 SVG/HTML，无 ECharts、Chart.js、Canvas 或远程依赖。
Preview：preview-ops-01.png 至 03.png 均为 1600×920。

```

退出码：`0`

## Preview

- `preview-ops-01.png`：1600 × 920，102.9 KiB
- `preview-ops-02.png`：1600 × 920，80.8 KiB
- `preview-ops-03.png`：1600 × 920，110.2 KiB

## 原始模板保留

字节级对比详见 `docs/ORIGINAL_PRESERVATION.md`。原始 Lupi、Basics、Glance、Interactive Gallery、Mono token、公开案例和原预览资源均保持不变。

## 限制

当前容器中的 Chromium 无法正常启动 GPU/软件光栅化进程，因此没有对完整 Ops Gallery 进行浏览器截图回归。已使用以下替代验证：

1. JavaScript 语法检查；
2. 28 个数据配置完整性检查；
3. 28 个 renderer 最小 DOM 执行检查；
4. HTML 内联脚本语法和重复 ID 检查；
5. Preview 使用同一原生 SVG 绘图语法生成并人工检查。
