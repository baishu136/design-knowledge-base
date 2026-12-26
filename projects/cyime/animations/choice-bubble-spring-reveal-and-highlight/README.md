# 长按胶囊弹簧展开与跟手圆盘高亮（9813）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9813) · 独立 Web 演示录制，动图经过采样和停帧。

[![长按胶囊弹簧展开与跟手圆盘高亮（9813）](../../../../previews/cyime/9813.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9813)

ID：`cyime.animation.choice-bubble-spring-reveal-and-highlight` · source-verified · 原项目未运行

长按压暗键区，浮标以 0.8/800 弹簧横向展开多格胶囊，横滑时强调圆盘以 0.7/1000 弹簧回弹追踪并连续插值字号字重；普通按压抬手滞留 60ms 后 90ms 快淡出。

适用：重音/符号长按选择器与单键按压预览。

不适用：松手后仍需停留等待二次点击的持久菜单。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](../../components/key-choice-bubble-overlay/examples/demo.html) · [范围与验证](../../components/key-choice-bubble-overlay/examples/example.json)
