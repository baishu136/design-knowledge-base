# flutter-slidable 动画复核 · 2026-12-28

基线 [`1b4bb7a1f26e`](https://github.com/letsar/flutter_slidable/tree/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c) · 复核 master [`1b4bb7a1f26e`](https://github.com/letsar/flutter_slidable/tree/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c)。master 浅克隆，115 个 Git blob，git fsck --full 通过。未安装 Flutter 或运行上游脚本。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [固定操作层揭示（8701）](../animations/behind-reveal/README.md) | `1b4bb7a1f26e` | 相同 | 曝光区外的按钮留在最终位置，前景移开后逐渐露出。 |
| [操作区同步伸展（8702）](../animations/stretch-reveal/README.md) | `1b4bb7a1f26e` | 相同 | 面板主轴长度随可见空间增长，全部按钮一起展宽。 |
| [操作组整体滑入（8703）](../animations/scroll-reveal/README.md) | `1b4bb7a1f26e` | 相同 | 操作组保持最终尺寸，从面板外随前景一起滑入。 |
| [逐项抽屉展开（8704）](../animations/drawer-reveal/README.md) | `1b4bb7a1f26e` | 相同 | 多个按钮从同一侧边分别移动到自己的位置，前后项部分覆盖。 |
