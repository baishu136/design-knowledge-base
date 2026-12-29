# 聚焦洞口移动与中途换卡（1801）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1801) · 独立 Web 演示录制，动图经过采样和停帧。

[![聚焦洞口移动与中途换卡（1801）](../../../../previews/driver-js/1801.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1801)

ID：`driver-js.animation.stage-transfer` · source-verified · 原项目未运行

开口从旧矩形靠向新目标，位置和宽高一起变化，后续步骤中途出现提示卡。

适用：真实页面的逐步说明

不适用：固定速度镜头跟随或不稳定的虚拟化目标

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `7c442ae7e272`。

[交互 HTML 演示](../../components/guided-spotlight/examples/demo.html) · [范围与验证](../../components/guided-spotlight/examples/example.json)
