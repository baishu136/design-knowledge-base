# Label 端点停留与弹性回读（6620）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6620) · 独立 Web 演示录制，动图经过采样和停帧。

[![Label 端点停留与弹性回读（6620）](../../../../previews/lilt/6620.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6620)

ID：`lilt.animation.marquee` · source-verified · 原项目未运行

文字停一下，匀速移到末尾，停留后弹回。

适用：单行长标题

不适用：关键信息必须立即可读

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/label/examples/demo.html) · [差异及实测范围](../../components/label/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
