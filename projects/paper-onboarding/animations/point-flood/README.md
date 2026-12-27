# 目标分页点向外扩色（7701）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7701) · 独立 Web 演示录制，动图经过采样和停帧。

[![目标分页点向外扩色（7701）](../../../../previews/paper-onboarding/7701.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7701)

ID：`paper-onboarding.animation.point-flood` · source-verified · 原项目未运行

新页面颜色从目标点附近扩展到整个画面。

适用：目标位置明确的整页主题变化

不适用：视图外目标、低对比闪变或大面积半透明媒体

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。与组件共用独立 Web 示例。原生 SDK 未运行，具体差异见 HTML 示例元数据。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `6d11dda69156`。

[交互 HTML 演示](../../components/intro-pages/examples/demo.html) · [范围与验证](../../components/intro-pages/examples/example.json)
