# 文字流光等待态（3617）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3617) · 独立 Web 演示录制，动图经过采样和停帧。

[![文字流光等待态（3617）](../../../../previews/cherry-studio/3617.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3617)

ID：`cherry-studio.animation.text-shimmer` · source-verified · 原项目未运行

前景色渐变背景在裁成文字的区域移动，连续3秒循环。

适用：短等待文案

不适用：长篇可读正文或低功耗界面持续常驻

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c3263227592a`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
