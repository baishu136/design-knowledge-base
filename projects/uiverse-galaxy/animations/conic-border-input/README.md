# @property 旋转锥形流光边框输入框（7627）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7627) · 独立 Web 演示录制，动图经过采样和停帧。

[![@property 旋转锥形流光边框输入框（7627）](../../../../previews/uiverse-galaxy/7627.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7627)

ID：`uiverse-galaxy.animation.conic-border-input` · source-verified · 原项目未运行

聚焦或激活后利用全仓仅 2 份的 CSS @property --angle 声明驱动 conic-gradient 底边彩虹光带连续旋转。

适用：Akshdeep74644 原作；独立重写适配暗色对比并避免依赖 :valid 强制必填。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
