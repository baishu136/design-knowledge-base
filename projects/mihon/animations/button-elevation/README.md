# 交互驱动的按钮高度过渡（2612）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2612) · 独立 Web 演示录制，动图经过采样和停帧。

[![交互驱动的按钮高度过渡（2612）](../../../../previews/mihon/2612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2612)

ID：`mihon.animation.button-elevation` · source-verified · 原项目未运行

根据press/hover/focus/drag改变 elevation；并非缩放。

适用：有层次阴影的按钮

不适用：扁平工具栏中的所有按钮统一抬高

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `4823ba69ca65`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
