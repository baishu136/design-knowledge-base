# 34 枚分形冰晶与 46 片碎冰崩落（4621）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4621) · 独立 Web 演示录制，动图经过采样和停帧。

[![34 枚分形冰晶与 46 片碎冰崩落（4621）](../../../../previews/droiddeck/4621.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4621)

ID：`droiddeck.animation.frost-freeze-thaw` · source-verified · 原项目未运行

冻结会话时卡片缩至 0.82× 并沿四边凝结生长出 34 枚分形雪花冰晶，同时叠加冷色滤镜矩阵；解冻时冰层碎裂为 46 片受重力与旋转驱动的三角冰渣崩落。

适用：挂起/冻结应用会话、休眠状态反馈与创意游戏 UI。

不适用：高频刷新的金融图表或严重强调低能耗的常驻微件。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `bbb058a675f9`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
