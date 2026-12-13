# 可中断展开菜单（1614）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1614) · 独立 Web 演示录制，动图经过采样和停帧。

[![可中断展开菜单（1614）](../../../../previews/cherry-studio-app/1614.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1614)

ID：`cherry-studio-app.animation.menu-panel` · source-verified · 原项目未运行

32点外壳展开至测量尺寸；内容右移40→0、.97→1、blur2→0，并淡入。

适用：短列表锚定操作菜单

不适用：大面积多层实时blur或尚未测量即打开的面板

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `e6d157d2ea60`。

[交互 HTML 演示](../../components/menu/examples/demo.html) · [范围与验证](../../components/menu/examples/example.json)
