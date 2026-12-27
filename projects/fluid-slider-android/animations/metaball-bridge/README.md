# 双圆液桥随动变形（6702）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6702) · 独立 Web 演示录制，动图经过采样和停帧。

[![双圆液桥随动变形（6702）](../../../../previews/fluid-slider-android/6702.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6702)

ID：`fluid-slider-android.animation.metaball-bridge` · source-verified · 原项目未运行

滑条上沿与浮起的读数之间形成连续收窄的连接，横拖时整体跟手。

适用：宽底条到小圆的弹性连接

不适用：任意非圆形图块融合

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。与组件共用独立 Web 示例。原生 SDK 未运行，具体差异见 HTML 示例元数据。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `20ff3c9bc3e7`。

[交互 HTML 演示](../../components/fluid-slider/examples/demo.html) · [范围与验证](../../components/fluid-slider/examples/example.json)
