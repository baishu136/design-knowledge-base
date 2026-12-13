# 跨层焦点起跳与落地压缩（6624）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6624) · 独立 Web 演示录制，动图经过采样和停帧。

[![跨层焦点起跳与落地压缩（6624）](../../../../previews/lilt/6624.gif)](https://baishu136.github.io/design-knowledge-base/previews/#6624)

ID：`lilt.animation.cursor-leap` · source-verified · 原项目未运行

焦点框随换层脉冲升起并略微变宽，落地后短暂压扁再回到目标框。

适用：遥控器或掌机在同一焦点位置跨层交接。

不适用：连续滚动每一行都跳起，或把响应参数当固定时长。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3dbdc3fa3826`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
