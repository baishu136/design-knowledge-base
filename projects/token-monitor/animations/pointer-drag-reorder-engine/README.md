# 三模式指针拖拽重排引擎（9922）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9922) · 独立 Web 演示录制，动图经过采样和停帧。

[![三模式指针拖拽重排引擎（9922）](../../../../previews/token-monitor/9922.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9922)

ID：`token-monitor.animation.pointer-drag-reorder-engine` · source-verified · 原项目未运行

同一套纯几何指针求解器同时驱动纵向列表、横向条带与折行 Flex 网格三模式平滑拖拽重排，超过 4 px 门槛才激活以免误吞点击。

适用：仪表盘卡片编排、设置列表优先级排序与快捷栏自定义。

不适用：万级虚拟列表未分页场景。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
