# 逐字波浪浮动标签与中心双向展开下划线（7613）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7613) · 独立 Web 演示录制，动图经过采样和停帧。

[![逐字波浪浮动标签与中心双向展开下划线（7613）](../../../../previews/uiverse-galaxy/7613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7613)

ID：`uiverse-galaxy.animation.wave-label-underline-reveal` · source-verified · 原项目未运行

聚焦时标签各字符按 50ms 级联上浮 20px 并缩字变蓝，同时 2px 底线自中点向两侧对称展开至满宽。

适用：短标题（≤8 字符）单行登录或表单字段。

不适用：长标签、多行文本域或未改 :not(:placeholder-shown) 的非必填字段。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](../../components/wave-label-input/examples/demo.html) · [范围与验证](../../components/wave-label-input/examples/example.json)
