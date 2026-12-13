# 笔记更新时淡入与自适应高度（2618）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2618) · 独立 Web 演示录制，动图经过采样和停帧。

[![笔记更新时淡入与自适应高度（2618）](../../../../previews/mihon/2618.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2618)

ID：`mihon.animation.notes-reflow` · source-verified · 原项目未运行

初次显示没有淡入。更新时先换内容再从透明淡入，同时改变占位高度。

适用：手动保存后的说明、备注替换。

不适用：逐字流式输出或旧内容必须保留可读的对比视图。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `2cf5477dd036`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
