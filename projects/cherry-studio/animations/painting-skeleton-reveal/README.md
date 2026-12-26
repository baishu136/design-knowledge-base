# 马赛克色块骨架溶解显现（3620）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3620) · 独立 Web 演示录制，动图经过采样和停帧。

[![马赛克色块骨架溶解显现（3620）](../../../../previews/cherry-studio/3620.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3620)

ID：`cherry-studio.animation.painting-skeleton-reveal` · source-verified · 原项目未运行

生图占位闪烁最多 256 格圆角骨架块；真实图片就绪后各格瞬时采样对应区域均色，闭合缝隙并在 600 ms 内随机错峰溶解显现完整实拍图。

适用：AI 绘图结果显现、高清图库渐进揭幕。

不适用：极小缩略图或无实图色值的纯文字列表。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `1fa4611dbb5a`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
