# 胶囊按钮延展为阶梯菜单（4620）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4620) · 独立 Web 演示录制，动图经过采样和停帧。

[![胶囊按钮延展为阶梯菜单（4620）](../../../../previews/droiddeck/4620.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4620)

ID：`droiddeck.animation.step-out` · source-verified · 原项目未运行

保留按钮顶边，侧边和底边拉出一块带内凹圆角的面板，选项逐行上移浮现。

适用：贴合手柄焦点的少量操作。

不适用：没有稳定锚点的全屏表单。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `bbb058a675f9`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
