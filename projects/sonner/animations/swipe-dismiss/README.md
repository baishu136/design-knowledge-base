# 方向约束与速度滑走（1702）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1702) · 独立 Web 演示录制，动图经过采样和停帧。

[![方向约束与速度滑走（1702）](../../../../previews/sonner/1702.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1702)

ID：`sonner.animation.swipe-dismiss` · source-verified · 原项目未运行

正向跟手，逆向阻尼，释放时快速滑出或回位。

适用：可撤销的弱提示

不适用：滑动直接删除业务数据

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `0d32cb4cdab9`。

[交互 HTML 演示](../../components/toast-stack/examples/demo.html) · [范围与验证](../../components/toast-stack/examples/example.json)
