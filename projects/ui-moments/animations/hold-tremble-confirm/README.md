# 长按蓄力填充、预警微颤与收缩对勾（8613）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8613) · 独立 Web 演示录制，动图经过采样和停帧。

[![长按蓄力填充、预警微颤与收缩对勾（8613）](../../../../previews/ui-moments/8613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8613)

ID：`ui-moments.animation.hold-tremble-confirm` · source-verified · 原项目未运行

按住 1100ms 蓄力填满，至 55% 文字微颤预警；提前松手弹簧回退并短按提示，满时收缩为 50px 正圆反白描勾。

适用：高危破坏性操作确认按钮。

不适用：常规高频提交或列表中大面积批量使用。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](../../components/hold-confirm/examples/demo.html) · [范围与验证](../../components/hold-confirm/examples/example.json)
