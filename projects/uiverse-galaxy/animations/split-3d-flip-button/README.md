# 双色分裂错峰 3D 翻轴按钮（7623）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7623) · 独立 Web 演示录制，动图经过采样和停帧。

[![双色分裂错峰 3D 翻轴按钮（7623）](../../../../previews/uiverse-galaxy/7623.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7623)

ID：`uiverse-galaxy.animation.split-3d-flip-button` · source-verified · 原项目未运行

悬停或点击时左右两半幅分别绕内部 Z=-25px 轴心向相反方向翻转 90°，右半幅滞后 100 ms 形成紫黄机械翻牌韵律。

适用：nima-mollazadeh 原作；独立重写改用现代 clip-path 与原生按钮语义。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
