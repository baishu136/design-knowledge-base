# 图片捏合/双击缩放（1613）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1613) · 独立 Web 演示录制，动图经过采样和停帧。

[![图片捏合/双击缩放（1613）](../../../../previews/cherry-studio-app/1613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1613)

ID：`cherry-studio-app.animation.image-zoom` · source-verified · 原项目未运行

居中变换；双击以触点偏移为目标缩至2.5倍，再双击复位。

适用：附件图片预览

不适用：地图式焦点稳定缩放或医学/像素精确图像工具需增强数学模型

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `e6d157d2ea60`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
