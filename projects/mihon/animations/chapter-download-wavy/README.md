# 多态波浪章节下载指示器（2619）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2619) · 独立 Web 演示录制，动图经过采样和停帧。

[![多态波浪章节下载指示器（2619）](../../../../previews/mihon/2619.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2619)

ID：`mihon.animation.chapter-download-wavy` · source-verified · 原项目未运行

用同一圆环振幅零额外图标区分状态：排队态振幅 0（静止细环）、下载态振幅 0.6f（7 dp 波长波动），并支持确定进度与完成勾/重试四态切换。

适用：列表行离线下载队列、批处理任务状态徽章。

不适用：无文字辅助说明且必须区分精细字节速率的场景。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `2cf5477dd036`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
