# 机械滚轮数字循环与长按加速（8614）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8614) · 独立 Web 演示录制，动图经过采样和停帧。

[![机械滚轮数字循环与长按加速（8614）](../../../../previews/ui-moments/8614.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8614)

ID：`ui-moments.animation.odometer-digit-roll` · source-verified · 原项目未运行

十位与个位按增减方向独立弹性滚动 420ms，跨 9↔0 不倒车；长按 420ms 后由 140ms 几何加速至 45ms，触边左右轻晃 300ms。

适用：数量、人数与小范围整数调节。

不适用：大数字/浮点自由录入。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](../../components/odometer-stepper/examples/demo.html) · [范围与验证](../../components/odometer-stepper/examples/example.json)
