# 重叠与线性卡列（3804）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3804) · 独立 Web 演示录制，动图经过采样和停帧。

[![重叠与线性卡列（3804）](../../../../previews/fs-pager-view/3804.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3804)

ID：`fs-pager-view.animation.stack-spacing` · source-verified · 原项目未运行

同一缩放轨道通过不同页距控制邻页露出量。

适用：商品预览

不适用：要求卡片完全不相交的表单

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。与分页组件共用独立横向 HTML。用下拉菜单选择变换，用进度尺检查中间帧。未在 UIKit 验证。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `f90ab7d2ee68`。

[交互 HTML 演示](../../components/transform-pager/examples/demo.html) · [范围与验证](../../components/transform-pager/examples/example.json)
