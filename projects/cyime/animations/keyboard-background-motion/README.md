# 自适应帧率键盘背景慢速运镜（9818）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9818) · 独立 Web 演示录制，动图经过采样和停帧。

[![自适应帧率键盘背景慢速运镜（9818）](../../../../previews/cyime/9818.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9818)

ID：`cyime.animation.keyboard-background-motion` · source-verified · 原项目未运行

键盘壁纸在 1.0–1.12× 之间平滑放大、平移或三段轮播；依据最远角点移速自适应调整 50–400 ms 帧间隔以大幅省电。

适用：移动键盘皮肤、桌面常驻壁纸面板与低功耗慢运镜。

不适用：需要高帧率响应的交互游戏或强信息前景无暗化遮罩。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
