# Dialog 上方落入（6615）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6615) · 独立 Web 演示录制，动图经过采样和停帧。

[![Dialog 上方落入（6615）](../../../../previews/lilt/6615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6615)

ID：`lilt.animation.dialog-drop` · source-verified · 原项目未运行

居中对话框从上方落下，竖向用 Default 代替 Smooth。

适用：阻断式确认

不适用：后台无须回应的通知

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/dialog/examples/demo.html) · [差异及实测范围](../../components/dialog/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
