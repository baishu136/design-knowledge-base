# 32 频段梅尔镜像声带波形（9819）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9819) · 独立 Web 演示录制，动图经过采样和停帧。

[![32 频段梅尔镜像声带波形（9819）](../../../../previews/cyime/9819.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9819)

ID：`cyime.animation.sound-ribbon-spectrum` · source-verified · 原项目未运行

32 段对数梅尔频谱插值为 128 点水平镜像丝带波形，左低频右高频，快攻（32）慢放（7）包络让语音轮廓稳定可读。

适用：实时语音字幕条、语音输入 HUD 与无障碍发声反馈。

不适用：需精确 dB 读数的专业音频示波仪。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
