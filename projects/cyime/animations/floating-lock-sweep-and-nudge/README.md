# 悬浮锁边双弧扫掠、拒拖抖动与贴底停靠（9815）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9815) · 独立 Web 演示录制，动图经过采样和停帧。

[![悬浮锁边双弧扫掠、拒拖抖动与贴底停靠（9815）](../../../../previews/cyime/9815.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9815)

ID：`cyime.animation.floating-lock-sweep-and-nudge` · source-verified · 原项目未运行

长按底条 120ms 静默后强调色边框自底中点对称上扫至顶中点（锁 1000ms / 解锁 500ms）；锁定误拖时小锁 360ms 阻尼横抖 3 周期并闪边；贴底续顶 400ms 形变回归固定态。

适用：可浮动、可锁定、可停靠的工具窗或画中画卡片。

不适用：固定不可移动的静态弹窗。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](../../components/tri-state-floating-keyboard-container/examples/demo.html) · [范围与验证](../../components/tri-state-floating-keyboard-container/examples/example.json)
