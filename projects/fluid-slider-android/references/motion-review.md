# fluid-slider-android 动画复核 · 2026-12-28

基线 [`20ff3c9bc3e7`](https://github.com/Ramotion/fluid-slider-android/tree/20ff3c9bc3e78ded1628053b6f1781ebca4e598d) · 复核 master [`20ff3c9bc3e7`](https://github.com/Ramotion/fluid-slider-android/tree/20ff3c9bc3e78ded1628053b6f1781ebca4e598d)。默认分支 master 浅克隆，git fsck --full 通过，共 65 个 Git blob。仅检查源码与配置，未构建上游。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [数值气泡超调与回落（6701）](../animations/bubble-lift/README.md) | `20ff3c9bc3e7` | 相同 | 按住后读数上冲再停稳，松开或取消后返回底条。 |
| [双圆液桥随动变形（6702）](../animations/metaball-bridge/README.md) | `20ff3c9bc3e7` | 相同 | 滑条上沿与浮起的读数之间形成连续收窄的连接，横拖时整体跟手。 |
