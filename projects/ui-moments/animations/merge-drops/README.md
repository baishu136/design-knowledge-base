# Merge Drops 磁吸融球液滴（8622）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8622) · 独立 Web 演示录制，动图经过采样和停帧。

[![Merge Drops 磁吸融球液滴（8622）](../../../../previews/ui-moments/8622.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8622)

ID：`ui-moments.animation.merge-drops` · source-verified · 原项目未运行

拖动小液滴靠近主液滴时通过 SVG Gooey 滤镜实时拉丝融合，拉远后橡皮筋拉断并回弹合并。

适用：上传投放区、拖放组合与趣味微交互演示。

不适用：精确对齐网格或大量并发粒子融球。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
