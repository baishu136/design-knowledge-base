# Elastic String 弹性拨动琴弦（8623）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8623) · 独立 Web 演示录制，动图经过采样和停帧。

[![Elastic String 弹性拨动琴弦（8623）](../../../../previews/ui-moments/8623.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8623)

ID：`ui-moments.animation.elastic-string` · source-verified · 原项目未运行

拨动或点击拉扯 SVG 二次贝塞尔琴弦后，琴弦继承释放速度产生高频欠阻尼往复余震直至平静。

适用：分隔线微交互、音频调节反馈与玩具感阻尼控件。

不适用：干扰文字阅读或常驻重要操作区。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
