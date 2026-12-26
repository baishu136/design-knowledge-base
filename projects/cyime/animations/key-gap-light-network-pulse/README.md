# 键缝最短路光网脉冲与多态交互波纹（9812）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9812) · 独立 Web 演示录制，动图经过采样和停帧。

[![键缝最短路光网脉冲与多态交互波纹（9812）](../../../../previews/cyime/9812.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9812)

ID：`cyime.animation.key-gap-light-network-pulse` · source-verified · 原项目未运行

在键帽底层专属画布仅沿键缝传播主题色光效：打字沿 GapNet Dijkstra 最短路向外扩散（200ms，删除反向收缩），空格升起 190ms、回车横扫 260ms，切页经 Handoff 接力全盘色带。

适用：规整网格键盘（26/14/9/符号/分体/玻璃）氛围与操作状态提示。

不适用：非横平竖直键缝的蜂窝六边形键盘（源码显式禁用）。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
