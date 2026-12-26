# 胶囊开关弹性过冲滑移与双图标互换（7612）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7612) · 独立 Web 演示录制，动图经过采样和停帧。

[![胶囊开关弹性过冲滑移与双图标互换（7612）](../../../../previews/uiverse-galaxy/7612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7612)

ID：`uiverse-galaxy.animation.bubble-toggle-overshoot` · source-verified · 原项目未运行

选中时轨道灰转绿，圆形滑块带弹性过冲右移并镜像投影，拖尾短条同步滑动，内部叉号缩至 0、对勾弹至 1。

适用：设置面板二态功能开关。

不适用：三态选择、跟手拖拽开关或未改 transform 前的密集大表格批量切换。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](../../components/bubble-icon-toggle/examples/demo.html) · [范围与验证](../../components/bubble-icon-toggle/examples/example.json)
