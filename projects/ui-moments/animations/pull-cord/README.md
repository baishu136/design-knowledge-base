# Pull Cord 阻尼拉绳开关（8621）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8621) · 独立 Web 演示录制，动图经过采样和停帧。

[![Pull Cord 阻尼拉绳开关（8621）](../../../../previews/ui-moments/8621.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8621)

ID：`ui-moments.animation.pull-cord` · source-verified · 原项目未运行

向下拖拽或点击灯绳触发物理开关灯，松手后绳结沿阻尼弹簧纵向回弹并伴随微摆。

适用：深浅主题彩蛋开关、阅读灯控制与拟物微交互。

不适用：高频批量操作表单或无障碍纯文本工具栏。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
