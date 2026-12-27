# 下载→环形进度→就绪变形胶囊（7626）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7626) · 独立 Web 演示录制，动图经过采样和停帧。

[![下载→环形进度→就绪变形胶囊（7626）](../../../../previews/uiverse-galaxy/7626.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7626)

ID：`uiverse-galaxy.animation.morph-download-pill` · source-verified · 原项目未运行

激活 :has(:checked) 后胶囊收缩为圆环，释放轨道旋点并同步底部充能填充，结束后重新展开为绿框「已就绪」。

适用：Na3ar-17 原作；独立重写压缩等待周期至 2.2 s 以便预览交互。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
