# number-flow 动画复核 · 2026-12-27

基线 [`41c1be83b218`](https://github.com/barvian/number-flow/tree/41c1be83b2180b28a4e56c42a8fea37f4cdaad63) · 复核 main [`41c1be83b218`](https://github.com/barvian/number-flow/tree/41c1be83b2180b28a4e56c42a8fea37f4cdaad63)。按默认分支取浅克隆并运行 git fsck --full，固定 418 个 Git blob。未安装依赖或执行上游项目。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [趋势进位与低位整圈滚动（2701）](../animations/digit-carry/README.md) | `41c1be83b218` | 相同 | 个位从 9 到 0 可只前进一格。启用连续插件时，变化位以下未变的数字也能转一圈。 |
| [跨千位的宽度补偿与符号交接（2702）](../animations/width-reflow/README.md) | `41c1be83b218` | 相同 | 数值区横向扩展，已有字形保持比例，新增分隔符淡入。 |
