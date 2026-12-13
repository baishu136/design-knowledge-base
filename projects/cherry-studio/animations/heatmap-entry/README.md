# 用量格子入场（3613）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3613) · 独立 Web 演示录制，动图经过采样和停帧。

[![用量格子入场（3613）](../../../../previews/cherry-studio/3613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3613)

ID：`cherry-studio.animation.heatmap-entry` · source-verified · 原项目未运行

格子从.7倍透明进入至正常尺寸。

适用：稀疏统计格子的首次出现

不适用：每次hover或每次数据轮询重播全部格子

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c3263227592a`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
