# 操作组整体滑入（8703）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8703) · 独立 Web 演示录制，动图经过采样和停帧。

[![操作组整体滑入（8703）](../../../../previews/flutter-slidable/8703.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8703)

ID：`flutter-slidable.animation.scroll-reveal` · source-verified · 原项目未运行

操作组保持最终尺寸，从面板外随前景一起滑入。

适用：操作顺序稳定且需要完整按钮宽度

不适用：希望每个按钮都立即可见

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。四条轨道共用一页。选择对应模式后左拖、展开或停在半程。未运行 Flutter 原件。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `1b4bb7a1f26e`。

[交互 HTML 演示](../../components/action-row/examples/demo.html) · [范围与验证](../../components/action-row/examples/example.json)
