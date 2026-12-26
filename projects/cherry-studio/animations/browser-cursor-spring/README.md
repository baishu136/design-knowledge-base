# 8 弹簧解析弧线 AI 指针（3619）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3619) · 独立 Web 演示录制，动图经过采样和停帧。

[![8 弹簧解析弧线 AI 指针（3619）](../../../../previews/cherry-studio/3619.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3619)

ID：`cherry-studio.animation.browser-cursor-spring` · source-verified · 原项目未运行

由 x/y/heading/stretch/scoot/rotation/visibility/progress 八枚解析阻尼弹簧驱动智能指针，沿三次弧线飞行并随速度拉伸朝向，抵达后模拟点击压弹。

适用：AI 浏览器代理自动化演示、教学引导光标与协同指针。

不适用：替代真实用户原生鼠标光标。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `1fa4611dbb5a`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
