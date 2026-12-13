# 主按钮按压与高亮光晕（4611）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4611) · 独立 Web 演示录制，动图经过采样和停帧。

[![主按钮按压与高亮光晕（4611）](../../../../previews/droiddeck/4611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4611)

ID：`droiddeck.animation.button-press` · source-verified · 原项目未运行

按下缩至.955，hover/focus扩至1.02，阴影rest6→hot14dp。

适用：游戏启动等高优先级动作

不适用：密集列表每个小按钮都常驻大型彩色阴影

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `f65e7a3d436b`。

[交互 HTML 演示](../../components/primary-button/examples/demo.html) · [范围与验证](../../components/primary-button/examples/example.json)
