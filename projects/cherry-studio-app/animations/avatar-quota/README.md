# 头像描边闪光与额度弧交接（1618）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1618) · 独立 Web 演示录制，动图经过采样和停帧。

[![头像描边闪光与额度弧交接（1618）](../../../../previews/cherry-studio-app/1618.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1618)

ID：`cherry-studio-app.animation.avatar-quota` · source-verified · 原项目未运行

装饰环上短高光只掠过一次。数据到达后装饰层淡去，同一圈线退到剩余额度。

适用：订阅额度异步到达，头像保留。

不适用：精确读数仅靠细描边表达，或输入比例未归一化。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `905e795884ae`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
