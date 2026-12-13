# Cursor 四边反色焦点（6613）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6613) · 独立 Web 演示录制，动图经过采样和停帧。

[![Cursor 四边反色焦点（6613）](../../../../previews/lilt/6613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6613)

ID：`lilt.animation.cursor-glide` · source-verified · 原项目未运行

光标朝移动方向伸展，再由较慢的后缘收拢。

适用：键盘、遥控器菜单

不适用：没有稳定焦点目标的自由手绘

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[独立 HTML 行为演示](../../components/list/examples/demo.html) · [差异及实测范围](../../components/list/examples/example.json) · [求解器与帧调度](../../architecture/overview.md) · [独立 Go 数值例](examples/README.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。
