# 3D 透视 Y 轴 180° 双面翻转（7614）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7614) · 独立 Web 演示录制，动图经过采样和停帧。

[![3D 透视 Y 轴 180° 双面翻转（7614）](../../../../previews/uiverse-galaxy/7614.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7614)

ID：`uiverse-galaxy.animation.card-3d-y-flip` · source-verified · 原项目未运行

在 1000px 透视空间内，悬停卡片令双面容器 800ms 绕 Y 轴旋转 180°，过 90° 切换显露背面。

适用：闪卡记忆、双面摘要与说明揭晓卡。

不适用：需长期操作背面表单或划选复制文字的业务卡片。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](../../components/flip-3d-card/examples/demo.html) · [范围与验证](../../components/flip-3d-card/examples/example.json)
