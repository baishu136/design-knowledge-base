# 页面共享轴过渡（2616）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2616) · 独立 Web 演示录制，动图经过采样和停帧。

[![页面共享轴过渡（2616）](../../../../previews/mihon/2616.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2616)

ID：`mihon.animation.shared-axis-navigation` · source-verified · 原项目未运行

Material shared axis X 表达向前/返回；不是共享元素封面过渡。

适用：有明确层级的页面进入/返回

不适用：将shared axis误用为具有同一封面ID的共享元素动画

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `4823ba69ca65`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
