# 按键实测 Hermite 压弹与方形粒子炫光（9811）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9811) · 独立 Web 演示录制，动图经过采样和停帧。

[![按键实测 Hermite 压弹与方形粒子炫光（9811）](../../../../previews/cyime/9811.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9811)

ID：`cyime.animation.keycap-hermite-press-glow` · source-verified · 原项目未运行

按下首帧即压弹（83ms 压至 0.667 最小、167–183ms 超调 1.052、235ms 归 1），同步生成 4 枚跟随主题邻近色的旋转方片微光粒子向外慢移 500ms 淡出。

适用：软键盘字母键、九键与功能键即时按压反馈。

不适用：极低端无硬件加速设备或无键帽边界的纯文本条。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
