# 5×5 程序化点阵加载器（1620）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1620) · 独立 Web 演示录制，动图经过采样和停帧。

[![5×5 程序化点阵加载器（1620）](../../../../previews/cherry-studio-app/1620.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1620)

ID：`cherry-studio-app.animation.dot-matrix-loaders` · source-verified · 原项目未运行

三套 5×5 点阵数学波形循环：Square19（1700 ms Lissajous 轨迹）、Square20（1600 ms 周界扭转）与 PrismSweep（1400 ms 对角棱镜扫光）。

适用：AI 思考状态、微型工具指示与硬件风格加载态。

不适用：需要精确完成百分比的传输任务。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `905e795884ae`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
