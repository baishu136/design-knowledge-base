# 非循环边缘阻尼回拉（4702）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4702) · 独立 Web 演示录制，动图经过采样和停帧。

[![非循环边缘阻尼回拉（4702）](../../../../previews/embla-carousel/4702.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4702)

ID：`embla-carousel.animation.edge-return` · source-verified · 原项目未运行

继续外拉时增量被削弱，释放后恢复有效位置。

适用：有明确终点的图集

不适用：无限循环或整页返回手势优先的容器

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c543bb7d557d`。

[交互 HTML 演示](../../components/snap-rail/examples/demo.html) · [范围与验证](../../components/snap-rail/examples/example.json)
