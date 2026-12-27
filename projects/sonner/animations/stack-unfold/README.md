# 异高通知堆叠展开（1701）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1701) · 独立 Web 演示录制，动图经过采样和停帧。

[![异高通知堆叠展开（1701）](../../../../previews/sonner/1701.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1701)

ID：`sonner.animation.stack-unfold` · source-verified · 原项目未运行

露边卡片逐层拉开并显出内容。

适用：通知中心预览

不适用：大量常驻行

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `0d32cb4cdab9`。

[交互 HTML 演示](../../components/toast-stack/examples/demo.html) · [范围与验证](../../components/toast-stack/examples/example.json)
