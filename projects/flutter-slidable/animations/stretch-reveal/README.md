# 操作区同步伸展（8702）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8702) · 独立 Web 演示录制，动图经过采样和停帧。

[![操作区同步伸展（8702）](../../../../previews/flutter-slidable/8702.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8702)

ID：`flutter-slidable.animation.stretch-reveal` · source-verified · 原项目未运行

面板主轴长度随可见空间增长，全部按钮一起展宽。

适用：等宽短标签或图标

不适用：复杂富文本或固定长按钮

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。四条轨道共用一页。选择对应模式后左拖、展开或停在半程。未运行 Flutter 原件。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `1b4bb7a1f26e`。

[交互 HTML 演示](../../components/action-row/examples/demo.html) · [范围与验证](../../components/action-row/examples/example.json)
