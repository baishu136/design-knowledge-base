# 双色块对角追逐四象限加载器（7617）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7617) · 独立 Web 演示录制，动图经过采样和停帧。

[![双色块对角追逐四象限加载器（7617）](../../../../previews/uiverse-galaxy/7617.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7617)

ID：`uiverse-galaxy.animation.dual-block-chase-loader` · source-verified · 原项目未运行

两个 30px 互补色块对角排布，以 2.4s 周期沿正方形四边步进互换位置，每象限末端带柔和过冲弹停。

适用：全屏或卡片级不确定时长加载占位。

不适用：确定进度百分比任务或未缩放容器的极小行内按钮。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
