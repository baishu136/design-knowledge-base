# 沉浸阅读控制层（2615）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2615) · 独立 Web 演示录制，动图经过采样和停帧。

[![沉浸阅读控制层（2615）](../../../../previews/mihon/2615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2615)

ID：`mihon.animation.reader-bars` · source-verified · 原项目未运行

顶栏上滑、底栏下滑、纵向导航向所在侧滑出，同时透明度变化。

适用：阅读器、看图器的临时控制层

不适用：需要持续可见的重要错误或播放状态

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `4823ba69ca65`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
