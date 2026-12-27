# 固定步长吸附翻页（4701）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4701) · 独立 Web 演示录制，动图经过采样和停帧。

[![固定步长吸附翻页（4701）](../../../../previews/embla-carousel/4701.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4701)

ID：`embla-carousel.animation.snap-seek` · source-verified · 原项目未运行

整条轨道带速度向新吸附点靠拢，尾段逐渐停稳。

适用：有限页面导航

不适用：要求严格固定时间完成的转场

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c543bb7d557d`。

[交互 HTML 演示](../../components/snap-rail/examples/demo.html) · [范围与验证](../../components/snap-rail/examples/example.json)
