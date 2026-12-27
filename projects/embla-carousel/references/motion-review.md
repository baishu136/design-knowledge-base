# embla-carousel 动画复核 · 2026-12-28

基线 [`c543bb7d557d`](https://github.com/davidjerleke/embla-carousel/tree/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd) · 复核 master [`c543bb7d557d`](https://github.com/davidjerleke/embla-carousel/tree/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd)。按默认分支取浅克隆并运行 git fsck --full，固定 3678 个 Git blob。未安装依赖或执行上游项目。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [固定步长吸附翻页（4701）](../animations/snap-seek/README.md) | `c543bb7d557d` | 相同 | 整条轨道带速度向新吸附点靠拢，尾段逐渐停稳。 |
| [非循环边缘阻尼回拉（4702）](../animations/edge-return/README.md) | `c543bb7d557d` | 相同 | 继续外拉时增量被削弱，释放后恢复有效位置。 |
