# Control 延迟等待与结果换位（6611）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6611) · 独立 Web 演示录制，动图经过采样和停帧。

[![Control 延迟等待与结果换位（6611）](../../../../previews/lilt/6611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6611)

ID：`lilt.animation.busy-result` · source-verified · 原项目未运行

短成功不显示结果。慢请求进入三点等待，按钮完成后勾或叉从下方换入。

适用：异步提交与局部失败

不适用：需要精确百分比的长下载

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/button/examples/demo.html) · [差异及实测范围](../../components/button/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
