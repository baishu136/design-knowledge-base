# 四层霓虹星芒渐变遮罩追光加载器（7631）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7631) · 独立 Web 演示录制，动图经过采样和停帧。

[![四层霓虹星芒渐变遮罩追光加载器（7631）](../../../../previews/uiverse-galaxy/7631.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7631)

ID：`uiverse-galaxy.animation.neon-star-mask-loader` · source-verified · 原项目未运行

4 层同心八角星轨挂载 SVG 高斯发光滤镜与垂直渐变 <mask>，蓝紫双层 stroke-dasharray 正反向错峰追光。

适用：VashonG 原作；独立重写保留精确周长比例与发光遮罩层次。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
