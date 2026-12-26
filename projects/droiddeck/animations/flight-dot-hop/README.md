# 胶囊坍缩与速度拉伸飞点交接（4624）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4624) · 独立 Web 演示录制，动图经过采样和停帧。

[![胶囊坍缩与速度拉伸飞点交接（4624）](../../../../previews/droiddeck/4624.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4624)

ID：`droiddeck.animation.flight-dot-hop` · source-verified · 原项目未运行

点击源胶囊后先压扁坍缩为圆点，再沿上方拱起 80 px 的二次贝塞尔抛物线按速度切线方向拉伸飞行，半程回调唤醒目标槽位高亮。

适用：跨区收藏加入、导航切换视觉锚点与消息投递反馈。

不适用：无空间方位关系的同位原地切换。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `bbb058a675f9`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
