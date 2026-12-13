# 快滚条显隐与拖动（2614）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2614) · 独立 Web 演示录制，动图经过采样和停帧。

[![快滚条显隐与拖动（2614）](../../../../previews/mihon/2614.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2614)

ID：`mihon.animation.fast-scroller` · source-verified · 原项目未运行

滚动显现、停留2秒、按平台时长淡出。

适用：超长书库列表/网格

不适用：不能估算总滚动范围的无界内容或仅靠细条提供唯一导航

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `4823ba69ca65`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
