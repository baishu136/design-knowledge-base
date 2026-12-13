# Scroll 焦点距离错峰（6622）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6622) · 独立 Web 演示录制，动图经过采样和停帧。

[![Scroll 焦点距离错峰（6622）](../../../../previews/lilt/6622.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6622)

ID：`lilt.animation.scroll-wave` · source-verified · 原项目未运行

父容器先到新位置，离焦点越远的行越晚收拢。

适用：方向键分行浏览

不适用：精密同步表格或大规模虚拟列表

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/list/examples/demo.html) · [差异及实测范围](../../components/list/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
