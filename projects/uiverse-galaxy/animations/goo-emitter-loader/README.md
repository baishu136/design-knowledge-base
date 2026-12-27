# SVG #goo 五路融球汇流加载器（7628）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7628) · 独立 Web 演示录制，动图经过采样和停帧。

[![SVG #goo 五路融球汇流加载器（7628）](../../../../previews/uiverse-galaxy/7628.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7628)

ID：`uiverse-galaxy.animation.goo-emitter-loader` · source-verified · 原项目未运行

5 路错峰圆球沿水平轴穿过中心核，经真实 SVG feGaussianBlur + alpha 矩阵（18 -7）形成连续液态拉丝与吞吐膨大。

适用：Nawsome 原作；独立重写改用暗色霓虹渐变并增加实时 stdDeviation 滑杆。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
