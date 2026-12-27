# 指针锚定滚轮缩放（5701）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5701) · 独立 Web 演示录制，动图经过采样和停帧。

[![指针锚定滚轮缩放（5701）](../../../../previews/panzoom/5701.gif)](https://baishu136.github.io/design-knowledge-base/previews/#5701)

ID：`panzoom.animation.focal-zoom` · source-verified · 原项目未运行

放大或缩小，同时修正平移，使指针所指内容尽量保持静止。

适用：精确查看局部细节

不适用：完全由浏览器原生滚动接管的页面

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `1c8de6bc5d64`。

[交互 HTML 演示](../../components/zoom-viewport/examples/demo.html) · [范围与验证](../../components/zoom-viewport/examples/example.json)
