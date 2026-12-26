# 3D 按钮三层非对称抬升与瞬时按压（7611）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7611) · 独立 Web 演示录制，动图经过采样和停帧。

[![3D 按钮三层非对称抬升与瞬时按压（7611）](../../../../previews/uiverse-galaxy/7611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7611)

ID：`uiverse-galaxy.animation.pushable-depth-press` · source-verified · 原项目未运行

悬停时顶面弹性预抬且阴影拉开、亮度提升；按下在 34ms 内极速压扁贴近底座；松手以 600ms 柔缓回弹归位。

适用：主 CTA 按钮、确认提交、实体按键隐喻。

不适用：高频密集工具栏或无纵向溢出余量的紧凑单元格。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](../../components/pushable-3d-button/examples/demo.html) · [范围与验证](../../components/pushable-3d-button/examples/example.json)
