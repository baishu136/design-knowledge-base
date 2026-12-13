# 场景升降面板与内容错峰（4616）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4616) · 独立 Web 演示录制，动图经过采样和停帧。

[![场景升降面板与内容错峰（4616）](../../../../previews/droiddeck/4616.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4616)

ID：`droiddeck.animation.lift-sheet` · source-verified · 原项目未运行

背景缩至.95，面板升起，启动按钮随动，12段内容分批显现。

适用：全屏游戏Hero的设置/操作层

不适用：普通短确认框或不需要按钮联动的轻量菜单

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `f65e7a3d436b`。

[交互 HTML 演示](../../components/lift-hero/examples/demo.html) · [范围与验证](../../components/lift-hero/examples/example.json)
