# 纸飞机起飞与已发送变形按钮（7621）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7621) · 独立 Web 演示录制，动图经过采样和停帧。

[![纸飞机起飞与已发送变形按钮（7621）](../../../../previews/uiverse-galaxy/7621.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7621)

ID：`uiverse-galaxy.animation.paper-plane-send` · source-verified · 原项目未运行

悬停旋转锥形光边与逐字波浪，激活后纸飞机加速拉起并拖出凝结尾迹，同时按钮文字下坠消散、勾号弹出切换「已发送」。

适用：marcelodolza 原作；独立重写改用可切换状态类取代原 :focus 临时触发以兼容触控与键盘。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
