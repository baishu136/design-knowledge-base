# 按钮四边扩张到启动场景（4615）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4615) · 独立 Web 演示录制，动图经过采样和停帧。

[![按钮四边扩张到启动场景（4615）](../../../../previews/droiddeck/4615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4615)

ID：`droiddeck.animation.launch-flood` · source-verified · 原项目未运行

按钮渐变圆角框按四边距离不同节奏铺满屏幕，背景缩至.96。

适用：按钮触发不可逆场景交接/启动加载

不适用：无后续场景却吞输入的装饰动画

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `f65e7a3d436b`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
