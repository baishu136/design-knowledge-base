# 输入框归位反馈（3611）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3611) · 独立 Web 演示录制，动图经过采样和停帧。

[![输入框归位反馈（3611）](../../../../previews/cherry-studio/3611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3611)

ID：`cherry-studio.animation.composer-dock` · source-verified · 原项目未运行

home→docked输入框向下18px、scale.985→1、opacity.98→1。

适用：首次对话后输入框回到固定位置的因果提示

不适用：泛化为任意两坐标之间共享元素过渡

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c3263227592a`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
