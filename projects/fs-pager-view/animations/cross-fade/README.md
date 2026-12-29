# 原位交叠淡换（3807）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3807) · 独立 Web 演示录制，动图经过采样和停帧。

[![原位交叠淡换（3807）](../../../../previews/fs-pager-view/3807.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3807)

ID：`fs-pager-view.animation.cross-fade` · source-verified · 原项目未运行

两张卡抵消滚动后按距离改变透明度。

适用：同构图前后对照

不适用：要求恒定亮度的素材

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。与分页组件共用独立横向 HTML。用下拉菜单选择变换，用进度尺检查中间帧。未在 UIKit 验证。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `f90ab7d2ee68`。

[交互 HTML 演示](../../components/transform-pager/examples/demo.html) · [范围与验证](../../components/transform-pager/examples/example.json)
