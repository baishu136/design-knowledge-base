# 受阻轻摇与静态位置闪边（1802）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1802) · 独立 Web 演示录制，动图经过采样和停帧。

[![受阻轻摇与静态位置闪边（1802）](../../../../previews/driver-js/1802.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1802)

ID：`driver-js.animation.blocked-nudge` · source-verified · 原项目未运行

提示卡左右振幅逐次减半，减少动态时保持位置，仅外圈褪色。

适用：引导步骤被拦截

不适用：正常成功反馈或高频输入校验

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `7c442ae7e272`。

[交互 HTML 演示](../../components/guided-spotlight/examples/demo.html) · [范围与验证](../../components/guided-spotlight/examples/example.json)
