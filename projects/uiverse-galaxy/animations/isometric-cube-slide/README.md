# 等轴测 3D 四方块循环滑移魔方（7629）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7629) · 独立 Web 演示录制，动图经过采样和停帧。

[![等轴测 3D 四方块循环滑移魔方（7629）](../../../../previews/uiverse-galaxy/7629.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7629)

ID：`uiverse-galaxy.animation.isometric-cube-slide` · source-verified · 原项目未运行

在 rotateX(60deg) rotateZ(45deg) 等轴测坐标系下，4 组三面立柱方块沿网格通道以 800 ms 接力滑移永不相撞。

适用：Nawsome 原作；独立重写补齐 role="status" 与周期滑杆。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
