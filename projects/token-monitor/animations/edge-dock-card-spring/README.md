# 贴边停靠详情卡跨窗解析弹簧与幽灵交叉淡入（9913）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9913) · 独立 Web 演示录制，动图经过采样和停帧。

[![贴边停靠详情卡跨窗解析弹簧与幽灵交叉淡入（9913）](../../../../previews/token-monitor/9913.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9913)

ID：`token-monitor.animation.edge-dock-card-spring` · source-verified · 原项目未运行

在 Edge Dock 不同单元格间切换焦点时，详情气泡卡与指心尖尾以欠阻尼解析弹簧（response 0.5s, damping 0.86, 上限 650ms）滑向新坐标与新高度，同时内部 DOM 通过幽灵克隆以 160ms 平滑交叉淡入淡出（文字不缩放变形），并与窗口淡入淡出（150/120ms）及轨道滑入（150ms）/羽化展开（600ms）协同。

适用：跨窗口/浮层位置连续跟随的侧栏详情卡、悬浮指标气泡或二级工具卡。

不适用：单文档内可直接用 CSS Transform 解决的普通局部弹窗。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](../../components/edge-dock-rail-and-card/examples/demo.html) · [范围与验证](../../components/edge-dock-rail-and-card/examples/example.json)
