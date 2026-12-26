# Gooey 液态融球加载环（7619）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7619) · 独立 Web 演示录制，动图经过采样和停帧。

[![Gooey 液态融球加载环（7619）](../../../../previews/uiverse-galaxy/7619.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7619)

ID：`uiverse-galaxy.animation.gooey-liquid-ring` · source-verified · 原项目未运行

同心双差速圆弧（10 s / 3 s）挂载真实 SVG 高斯模糊 + 透明阈值矩阵滤镜，产生液态拉丝与融断环动效。

适用：品牌等待页、液体状态可视化与创意 Spinner。

不适用：全屏超大尺寸或极弱 GPU 环境下无限并发。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
