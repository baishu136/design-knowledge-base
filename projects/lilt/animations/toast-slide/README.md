# Toast 底部提示替换（6623）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6623) · 独立 Web 演示录制，动图经过采样和停帧。

[![Toast 底部提示替换（6623）](../../../../previews/lilt/6623.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6623)

ID：`lilt.animation.toast-slide` · source-verified · 原项目未运行

底部非模态提示从下方进入，绘制顺序高于反色框。

适用：短状态提示

不适用：必须持久显示或响应的错误

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/toast/examples/demo.html) · [差异及实测范围](../../components/toast/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
