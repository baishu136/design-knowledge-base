# 自适应面板锚点进出（2611）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2611) · 独立 Web 演示录制，动图经过采样和停帧。

[![自适应面板锚点进出（2611）](../../../../previews/mihon/2611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2611)

ID：`mihon.animation.adaptive-sheet` · source-verified · 原项目未运行

手机从全高隐藏锚点滑至0；平板透明度0→1。

适用：带长内容与嵌套滚动的自适应选项面板

不适用：需要三档吸附点或能保证退出完成后卸载的场景，应另加状态机

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `4823ba69ca65`。

[交互 HTML 演示](../../components/adaptive-sheet/examples/demo.html) · [范围与验证](../../components/adaptive-sheet/examples/example.json)
