# 加减号 3D 翻面圆形开关（7625）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7625) · 独立 Web 演示录制，动图经过采样和停帧。

[![加减号 3D 翻面圆形开关（7625）](../../../../previews/uiverse-galaxy/7625.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7625)

ID：`uiverse-galaxy.animation.plus-minus-3d-switch` · source-verified · 原项目未运行

点击圆形开关时 clip-path 十字与一字在透视下绕 Y 轴 90° 交替翻面，并同步径向反转圆底明暗。

适用：Nawsome 原作；独立重写放大触控热区并补齐可见焦点环。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
