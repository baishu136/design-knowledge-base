# 四通道二阶物理数字滚轮动效（9911）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9911) · 独立 Web 演示录制，动图经过采样和停帧。

[![四通道二阶物理数字滚轮动效（9911）](../../../../previews/token-monitor/9911.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9911)

ID：`token-monitor.animation.numeric-glyph-roll` · source-verified · 原项目未运行

复刻 iOS 26.5 SwiftUI `.contentTransition(.numericText)` 质感：未变前后缀平滑位移，变动数位按增减方向自左向右空间波浪滚入/滚出，叠加 4 条闭式二阶阻尼响应（位移过冲、缩放、透明度与墨迹自适应高斯模糊）；另提供 420ms 四次缓出计数模式。

适用：高显著度 KPI 总量、费用、配额与大字实时读数。

不适用：未经视口预算裁切的数百行密集表格同时高频刷新。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
