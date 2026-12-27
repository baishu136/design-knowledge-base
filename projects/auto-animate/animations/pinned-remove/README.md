# 原位退出与邻项补位（3703）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3703) · 独立 Web 演示录制，动图经过采样和停帧。

[![原位退出与邻项补位（3703）](../../../../previews/auto-animate/3703.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3703)

ID：`auto-animate.animation.pinned-remove` · source-verified · 原项目未运行

旧内容固定在原位置逐渐消失，后排同时上移。

适用：删除记录或标签

不适用：复杂合并单元格需另行验证

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `cdaef5660220`。

[交互 HTML 演示](../../components/animated-list/examples/demo.html) · [范围与验证](../../components/animated-list/examples/example.json)
