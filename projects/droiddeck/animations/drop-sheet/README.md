# 顶部幕帘面板与解耦弹性按钮（4623）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4623) · 独立 Web 演示录制，动图经过采样和停帧。

[![顶部幕帘面板与解耦弹性按钮（4623）](../../../../previews/droiddeck/4623.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4623)

ID：`droiddeck.animation.drop-sheet` · source-verified · 原项目未运行

从屏幕顶部拉下带 12 个错峰内容项的快捷控制幕帘，底部手柄按钮通过独立 ride 弹簧与幕帘脱钩微微上弹跟随。

适用：掌机/移动端顶部快捷控制栏、下拉工具抽屉。

不适用：长篇复杂多层嵌套表单。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `bbb058a675f9`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
