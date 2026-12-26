# 空格语音双锁磁吸与底栏蓄力选字（9816）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9816) · 独立 Web 演示录制，动图经过采样和停帧。

[![空格语音双锁磁吸与底栏蓄力选字（9816）](../../../../previews/cyime/9816.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9816)

ID：`cyime.animation.space-voice-lock-and-bottom-lift-charge` · source-verified · 原项目未运行

长按空格以 0.62/520 弹簧浮出左右对称圆锁，滑入锁区时 0.55/700 弹簧涨大 1.12x 并向手指磁吸最多 8dp，松手闪环锁定；底栏原地按住 1000ms 加速蓄力满后 0.45 弹性鼓弹切扩选。

适用：按住说话录音锁、多分支长按确认与触控光标条。

不适用：离散点击按钮。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
