# panzoom 动画复核 · 2026-12-28

基线 [`1c8de6bc5d64`](https://github.com/timmywil/panzoom/tree/1c8de6bc5d644419f22319243cb013aa2dda9ef7) · 复核 main [`1c8de6bc5d64`](https://github.com/timmywil/panzoom/tree/1c8de6bc5d644419f22319243cb013aa2dda9ef7)。按默认分支取浅克隆并运行 git fsck --full，固定 64 个 Git blob。未安装依赖或执行上游项目。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [指针锚定滚轮缩放（5701）](../animations/focal-zoom/README.md) | `1c8de6bc5d64` | 相同 | 放大或缩小，同时修正平移，使指针所指内容尽量保持静止。 |
| [指数步进与居中复位（5702）](../animations/step-reset/README.md) | `1c8de6bc5d64` | 相同 | 点击按钮按比例缩放。复位同时回到初始倍率和起始位置。 |
