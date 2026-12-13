# Push 页面视差与返回预移（6621）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6621) · 独立 Web 演示录制，动图经过采样和停帧。

[![Push 页面视差与返回预移（6621）](../../../../previews/lilt/6621.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6621)

ID：`lilt.animation.page-stack` · source-verified · 原项目未运行

新页从右进入，旧页退到负三分之一屏宽。按返回先预移再决定离场。

适用：小屏分级导航

不适用：同一面板内的轻量选择

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/list/examples/demo.html) · [差异及实测范围](../../components/list/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
