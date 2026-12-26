# 果冻方块二维橡皮筋与定向拉伸回弹（8615）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8615) · 独立 Web 演示录制，动图经过采样和停帧。

[![果冻方块二维橡皮筋与定向拉伸回弹（8615）](../../../../previews/ui-moments/8615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8615)

ID：`ui-moments.animation.jelly-directional-stretch` · source-verified · 原项目未运行

拖动 62×62px 方块沿拖拽矢量定向拉长且垂直轴按 0.6 倍压窄，超界进入二维橡皮筋，松手携 0.35 倍速度二维阻尼弹簧弹回。

适用：浮动按钮磁吸、拖拽弹性动量反馈与触觉演示。

不适用：承载需保持清晰齐整排版文本的卡片或表单。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
