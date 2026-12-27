# 先让位再显现（3702）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3702) · 独立 Web 演示录制，动图经过采样和停帧。

[![先让位再显现（3702）](../../../../previews/auto-animate/3702.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3702)

ID：`auto-animate.animation.delayed-add` · source-verified · 原项目未运行

新行先占位，旧行让开后才浮现。

适用：插入可见清单

不适用：必须瞬时可读的报警

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `cdaef5660220`。

[交互 HTML 演示](../../components/animated-list/examples/demo.html) · [范围与验证](../../components/animated-list/examples/example.json)
