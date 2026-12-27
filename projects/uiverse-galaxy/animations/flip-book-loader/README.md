# 3D 透视自动翻页书本加载器（7630）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7630) · 独立 Web 演示录制，动图经过采样和停帧。

[![3D 透视自动翻页书本加载器（7630）](../../../../previews/uiverse-galaxy/7630.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7630)

ID：`uiverse-galaxy.animation.flip-book-loader` · source-verified · 原项目未运行

在 perspective: 600px 的渐变书封之上，4 页文档围绕右侧装订脊错峰绕 Y 轴翻折，营造轻盈阅读等待隐喻。

适用：Nawsome 原作；独立重写精简重复 SVG 为纯 CSS 文本线条并补减动静止帧。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
