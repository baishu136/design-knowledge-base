# 单容器纯 CSS 金属通行证 3D 翻转（7633）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7633) · 独立 Web 演示录制，动图经过采样和停帧。

[![单容器纯 CSS 金属通行证 3D 翻转（7633）](../../../../previews/uiverse-galaxy/7633.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7633)

ID：`uiverse-galaxy.animation.golden-pass-one-div` · source-verified · 原项目未运行

仅靠单个元素双伪元素（::before / ::after）叠加多层金属光泽径向与线性渐变及齿孔遮罩，实现 3D 双面通行证 180° 翻转。

适用：Galahhad 原作；文案中性化为 GOLDEN PASS 并补齐键盘按钮语义。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
