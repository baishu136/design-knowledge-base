# 方向感知选择浮层（3615）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3615) · 独立 Web 演示录制，动图经过采样和停帧。

[![方向感知选择浮层（3615）](../../../../previews/cherry-studio/3615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3615)

ID：`cherry-studio.animation.selector-shell` · source-verified · 原项目未运行

按浮层所在侧偏移半rem并从.95放大，外层同步fade；关闭缩小。

适用：model/provider选择器壳的出现

不适用：不同side改为同一方向而破坏触发点空间关系

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c3263227592a`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
