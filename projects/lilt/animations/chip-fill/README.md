# Chip 居中弹性下划线（6612）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6612) · 独立 Web 演示录制，动图经过采样和停帧。

[![Chip 居中弹性下划线（6612）](../../../../previews/lilt/6612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6612)

ID：`lilt.animation.chip-fill` · source-verified · 原项目未运行

下划线从文字中点向两侧长出，允许有限超调。

适用：不等宽单选或多选

不适用：需要跨项连续滑块的指示器

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/choice/examples/demo.html) · [差异及实测范围](../../components/choice/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
