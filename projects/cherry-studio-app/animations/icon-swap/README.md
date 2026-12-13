# 固定槽位的图标替换弹簧（1617）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1617) · 独立 Web 演示录制，动图经过采样和停帧。

[![固定槽位的图标替换弹簧（1617）](../../../../previews/cherry-studio-app/1617.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1617)

ID：`cherry-studio-app.animation.icon-swap` · source-verified · 原项目未运行

外框与命中区固定，替换字形从 85% 弹入。透明度封顶后，大小仍可越过 100%。

适用：复制成功、收藏或发送状态在同一个操作位切换。

不适用：需要两幅图形路径逐点变形，或首次加载就必须播放。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `905e795884ae`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
