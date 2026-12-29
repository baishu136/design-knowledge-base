# fs-pager-view 动画复核 · 2026-12-29

基线 [`f90ab7d2ee68`](https://github.com/WenchaoD/FSPagerView/tree/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48) · 复核 master [`f90ab7d2ee68`](https://github.com/WenchaoD/FSPagerView/tree/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48)。master 浅克隆，git fsck --full 通过，83 个 blob。静态检查 Swift 与示例，未执行上游脚本或构建原生目标。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [封面透视扇列（3801）](../animations/cover-flow/README.md) | `f90ab7d2ee68` | 相同 | 邻卡在两侧转向并后退，中心卡展平。 |
| [立方共边翻页（3802）](../animations/cube-turn/README.md) | `f90ab7d2ee68` | 相同 | 去页与来页绕相邻边旋转。 |
| [正反摩天轮（3803）](../animations/wheel-orbit/README.md) | `f90ab7d2ee68` | 相同 | 相邻卡沿圆弧排列，跨过半页时切换亮度。 |
| [重叠与线性卡列（3804）](../animations/stack-spacing/README.md) | `f90ab7d2ee68` | 相同 | 同一缩放轨道通过不同页距控制邻页露出量。 |
| [缩出让位（3805）](../animations/zoom-out/README.md) | `f90ab7d2ee68` | 相同 | 卡片在离开中心的前 15% 迅速缩小，余程维持下限。 |
| [前页滑开与背页显露（3806）](../animations/depth-reveal/README.md) | `f90ab7d2ee68` | 相同 | 前页完整滑出，背页原位放大。 |
| [原位交叠淡换（3807）](../animations/cross-fade/README.md) | `f90ab7d2ee68` | 相同 | 两张卡抵消滚动后按距离改变透明度。 |
