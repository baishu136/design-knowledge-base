# 卡片至详情容器过渡（4618）

ID：`droiddeck.animation.page-flood` · source-verified · 原项目未运行

卡片原点手绘扩张到页面或目标Rect，内容在边缘完成后显现。

适用：有可信原点和身份匹配的卡片详情

不适用：把过期原点或不同窗口坐标直接lerp

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。没有实录预览。

[交互 HTML 演示](../../components/card-detail-host/examples/demo.html) · [范围与验证](../../components/card-detail-host/examples/example.json)
