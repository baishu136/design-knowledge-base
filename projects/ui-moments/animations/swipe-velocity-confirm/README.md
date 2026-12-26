# 滑动确认末端磁吸与速度阈值判定（8616）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8616) · 独立 Web 演示录制，动图经过采样和停帧。

[![滑动确认末端磁吸与速度阈值判定（8616）](../../../../previews/ui-moments/8616.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8616)

ID：`ui-moments.animation.swipe-velocity-confirm` · source-verified · 原项目未运行

向右拖拽滑块靠近最后 12px 进入平方根磁吸加速吸附；松手按位置 ≥88% 或惯性预测双规则提交并弹跳切对勾，否则携 0.4 倍速度弹回起点。

适用：支付确认、解锁、单手防误触提交条。

不适用：高频普通点击操作或宽度不足 180px 的极窄容器。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
