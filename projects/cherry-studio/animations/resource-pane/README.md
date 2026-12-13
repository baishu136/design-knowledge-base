# 资源栏宽度展开（3614）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3614) · 独立 Web 演示录制，动图经过采样和停帧。

[![资源栏宽度展开（3614）](../../../../previews/cherry-studio/3614.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3614)

ID：`cherry-studio.animation.resource-pane` · source-verified · 原项目未运行

侧栏width0→目标宽并淡入，拖动时即时跟随。

适用：桌面主从面板

不适用：大量复杂子树每帧全布局或手势期间仍加缓动

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c3263227592a`。

[交互 HTML 演示](../../components/resource-pane/examples/demo.html) · [范围与验证](../../components/resource-pane/examples/example.json)
