# 重排位移与锚边修正（3701）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3701) · 独立 Web 演示录制，动图经过采样和停帧。

[![重排位移与锚边修正（3701）](../../../../previews/auto-animate/3701.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3701)

ID：`auto-animate.animation.retain-position` · source-verified · 原项目未运行

先提交新顺序，再让留存项从旧位置补到新位置。

适用：可排序列表

不适用：帧内反复测量全页

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `cdaef5660220`。

[交互 HTML 演示](../../components/animated-list/examples/demo.html) · [范围与验证](../../components/animated-list/examples/example.json)
