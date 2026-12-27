# 逐项抽屉展开（8704）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8704) · 独立 Web 演示录制，动图经过采样和停帧。

[![逐项抽屉展开（8704）](../../../../previews/flutter-slidable/8704.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8704)

ID：`flutter-slidable.animation.drawer-reveal` · source-verified · 原项目未运行

多个按钮从同一侧边分别移动到自己的位置，前后项部分覆盖。

适用：需要层叠感的多操作行

不适用：没有非零 flex 的子组件

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。四条轨道共用一页。选择对应模式后左拖、展开或停在半程。未运行 Flutter 原件。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `1b4bb7a1f26e`。

[交互 HTML 演示](../../components/action-row/examples/demo.html) · [范围与验证](../../components/action-row/examples/example.json)
