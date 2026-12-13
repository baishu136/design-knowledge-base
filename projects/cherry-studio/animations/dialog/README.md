# Dialog内容与遮罩（3612）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3612) · 独立 Web 演示录制，动图经过采样和停帧。

[![Dialog内容与遮罩（3612）](../../../../previews/cherry-studio/3612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3612)

ID：`cherry-studio.animation.dialog` · source-verified · 原项目未运行

遮罩淡入220ms，内容淡入并自下方进入260ms；两者退出200ms。

适用：桌面模态确认/设置

不适用：将淡入CSS当成已实现focus trap的完整Dialog

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c3263227592a`。

[交互 HTML 演示](../../components/dialog/examples/demo.html) · [范围与验证](../../components/dialog/examples/example.json)
