# 指数步进与居中复位（5702）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5702) · 独立 Web 演示录制，动图经过采样和停帧。

[![指数步进与居中复位（5702）](../../../../previews/panzoom/5702.gif)](https://baishu136.github.io/design-knowledge-base/previews/#5702)

ID：`panzoom.animation.step-reset` · source-verified · 原项目未运行

点击按钮按比例缩放。复位同时回到初始倍率和起始位置。

适用：工具栏缩放和恢复原图

不适用：高频滚轮和持续拖动

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `1c8de6bc5d64`。

[交互 HTML 演示](../../components/zoom-viewport/examples/demo.html) · [范围与验证](../../components/zoom-viewport/examples/example.json)
