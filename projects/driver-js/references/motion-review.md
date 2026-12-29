# driver-js 动画复核 · 2026-12-29

基线 [`7c442ae7e272`](https://github.com/nilbuild/driver.js/tree/7c442ae7e2722585de297ffe97b6e3e99e951b45) · 复核 master [`7c442ae7e272`](https://github.com/nilbuild/driver.js/tree/7c442ae7e2722585de297ffe97b6e3e99e951b45)。按默认分支取浅克隆并运行 git fsck --full，固定 307 个 Git blob。未安装依赖或执行上游项目。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [聚焦洞口移动与中途换卡（1801）](../animations/stage-transfer/README.md) | `7c442ae7e272` | 相同 | 开口从旧矩形靠向新目标，位置和宽高一起变化，后续步骤中途出现提示卡。 |
| [受阻轻摇与静态位置闪边（1802）](../animations/blocked-nudge/README.md) | `7c442ae7e272` | 相同 | 提示卡左右振幅逐次减半，减少动态时保持位置，仅外圈褪色。 |
