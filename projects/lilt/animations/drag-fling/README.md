# Scroll 拖动、橡皮筋与外推（6616）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6616) · 独立 Web 演示录制，动图经过采样和停帧。

[![Scroll 拖动、橡皮筋与外推（6616）](../../../../previews/lilt/6616.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6616)

ID：`lilt.animation.drag-fling` · source-verified · 原项目未运行

滚动边缘压缩越界距离并缩短滑块，释放按最后位移外推。

适用：小屏触控浏览

不适用：要求真实物理速度的惯性滚动

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/scroll/examples/demo.html) · [差异及实测范围](../../components/scroll/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
