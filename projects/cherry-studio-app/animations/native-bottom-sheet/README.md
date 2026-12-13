# 原生底部面板高度跟随（1615）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1615) · 独立 Web 演示录制，动图经过采样和停帧。

[![原生底部面板高度跟随（1615）](../../../../previews/cherry-studio-app/1615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1615)

ID：`cherry-studio-app.animation.native-bottom-sheet` · source-verified · 原项目未运行

原生面板在detent之间移动，JS外壳跟随native position更新可见高度。

适用：跨iOS/Android统一选项面板外壳

不适用：完全脱离native provider的浏览器直接复制

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `e6d157d2ea60`。

[交互 HTML 演示](../../components/bottom-sheet/examples/demo.html) · [范围与验证](../../components/bottom-sheet/examples/example.json)
