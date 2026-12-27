# 数值气泡超调与回落（6701）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6701) · 独立 Web 演示录制，动图经过采样和停帧。

[![数值气泡超调与回落（6701）](../../../../previews/fluid-slider-android/6701.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6701)

ID：`fluid-slider-android.animation.bubble-lift` · source-verified · 原项目未运行

按住后读数上冲再停稳，松开或取消后返回底条。

适用：手指会遮住读数的滑条

不适用：标签空间受限或需要文本编辑

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。与组件共用独立 Web 示例。原生 SDK 未运行，具体差异见 HTML 示例元数据。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `20ff3c9bc3e7`。

[交互 HTML 演示](../../components/fluid-slider/examples/demo.html) · [范围与验证](../../components/fluid-slider/examples/example.json)
