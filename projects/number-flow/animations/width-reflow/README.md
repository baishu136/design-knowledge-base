# 跨千位的宽度补偿与符号交接（2702）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2702) · 独立 Web 演示录制，动图经过采样和停帧。

[![跨千位的宽度补偿与符号交接（2702）](../../../../previews/number-flow/2702.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2702)

ID：`number-flow.animation.width-reflow` · source-verified · 原项目未运行

数值区横向扩展，已有字形保持比例，新增分隔符淡入。

适用：千分位与前后缀变化

不适用：无确定宽度或尚未加载字体的隐藏节点

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `41c1be83b218`。

[交互 HTML 演示](../../components/number-display/examples/demo.html) · [范围与验证](../../components/number-display/examples/example.json)
