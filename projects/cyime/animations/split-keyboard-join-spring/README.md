# 分体键盘吸合双半拉伸与合拢回弹（9814）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9814) · 独立 Web 演示录制，动图经过采样和停帧。

[![分体键盘吸合双半拉伸与合拢回弹（9814）](../../../../previews/cyime/9814.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9814)

ID：`cyime.animation.split-keyboard-join-spring` · source-verified · 原项目未运行

分体中缝拉窄过 8%（或续拖 3%）松手后，两半携松手初速度以 0.64/480 欠阻尼弹簧靠拢并逐排裁切拉伸，触碰瞬间切为整盘并产生 12% 轻压回弹。

适用：大屏/折叠屏分体工具栏或双栏面板拖合为单栏。

不适用：左右两半结构不可对接的异构布局。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
