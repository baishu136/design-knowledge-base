# Cursor 压缩、倾斜与跃迁（6614）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6614) · 独立 Web 演示录制，动图经过采样和停帧。

[![Cursor 压缩、倾斜与跃迁（6614）](../../../../previews/lilt/6614.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6614)

ID：`lilt.animation.cursor-press` · source-verified · 原项目未运行

OK 先压缩，释放有回摆。切层时上抬并横向扩张。

适用：焦点式按键反馈

不适用：要求指针和轮廓逐像素一致的编辑器

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/button/examples/demo.html) · [差异及实测范围](../../components/button/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
