# 图文短退长入（7703）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7703) · 独立 Web 演示录制，动图经过采样和停帧。

[![图文短退长入（7703）](../../../../previews/paper-onboarding/7703.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7703)

ID：`paper-onboarding.animation.content-exchange` · source-verified · 原项目未运行

新图文出现时旧内容迅速淡掉，标题和说明的相对距离也发生变化。

适用：简短插图说明

不适用：要求精确还原滚动位置的长内容

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。与组件共用独立 Web 示例。原生 SDK 未运行，具体差异见 HTML 示例元数据。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `6d11dda69156`。

[交互 HTML 演示](../../components/intro-pages/examples/demo.html) · [范围与验证](../../components/intro-pages/examples/example.json)
