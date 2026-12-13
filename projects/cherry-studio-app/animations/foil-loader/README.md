# 图片生成珠光 Shader（1612）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1612) · 独立 Web 演示录制，动图经过采样和停帧。

[![图片生成珠光 Shader（1612）](../../../../previews/cherry-studio-app/1612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1612)

ID：`cherry-studio-app.animation.foil-loader` · source-verified · 原项目未运行

珠光底上白色光带斜向扫过，显露光谱细纹与闪点，每2.4秒循环。

适用：图片生成占位的单卡反馈

不适用：无限滚动里大量并发全尺寸Shader或必须给出确定完成百分比

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `e6d157d2ea60`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
