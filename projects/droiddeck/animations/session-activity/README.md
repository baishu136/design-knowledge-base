# 会话Activity上下交接（4619）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4619) · 独立 Web 演示录制，动图经过采样和停帧。

[![会话Activity上下交接（4619）](../../../../previews/droiddeck/4619.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4619)

ID：`droiddeck.animation.session-activity` · source-verified · 原项目未运行

进入从父高100%向上到0并alpha.6→1；退出向父高100%下移。

适用：启动器和远端会话Activity的切换

不适用：复制成普通Compose局部卡片的变换规范

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `f65e7a3d436b`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
