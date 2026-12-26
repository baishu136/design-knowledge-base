# Leaf Tabs 3D 翻页选项卡（8620）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8620) · 独立 Web 演示录制，动图经过采样和停帧。

[![Leaf Tabs 3D 翻页选项卡（8620）](../../../../previews/ui-moments/8620.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8620)

ID：`ui-moments.animation.leaf-tabs` · source-verified · 原项目未运行

切换 D/W/M 周期时指示叶片在 3D 透视下抬升 translateZ(14px) 并绕 Y 轴翻转，联动柱状数据错峰重排。

适用：周/月/年统计切换、分段视图卡片。

不适用：选项过多（超过 5 项）或垂直堆叠窄列表。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
