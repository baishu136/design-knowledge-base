# Tide Progress 潮汐液面进度（8619）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8619) · 独立 Web 演示录制，动图经过采样和停帧。

[![Tide Progress 潮汐液面进度（8619）](../../../../previews/ui-moments/8619.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8619)

ID：`ui-moments.animation.tide-progress` · source-verified · 原项目未运行

液面随进度升降并伴随物理晃动波浪，进度文字通过双色裁剪在液面内外实时反相显示。

适用：存储用量、电池电量、水波下载进度等具象化仪表。

不适用：极小徽章尺寸或严禁动态纹理的金融报表。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
