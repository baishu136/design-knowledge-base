# 多目标标注顺序接力（2803）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2803) · 独立 Web 演示录制，动图经过采样和停帧。

[![多目标标注顺序接力（2803）](../../../../previews/rough-notation/2803.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2803)

ID：`rough-notation.animation.group-sequence` · source-verified · 原项目未运行

首个标注完成后，下一处才开始绘制。示例先画下划线，再扫过多行重点。

适用：有限步骤的阅读节奏

不适用：依赖上一步异步数据成功才允许开始的流程

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `668ba82ac89c`。

[交互 HTML 演示](../../components/inline-markup/examples/demo.html) · [范围与验证](../../components/inline-markup/examples/example.json)
