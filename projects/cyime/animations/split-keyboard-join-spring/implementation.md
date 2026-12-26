# 实现原理

起点冻结各排实测缝边，全程不拷贝位图、不重组按键，在单次 drawWithContent 内对左右两半逐排 clipRect+scale 拉伸，p>=1 触碰瞬间切换真实布局并转整卡回弹。

## 生命周期与快速触发

finally 兜底确保切换真实布局收敛。

## 框架无关行为

输入：分体调节中缝拖过 joinAt 阈值后松手。

状态从 `{"progress": 0.0, "joined": false}` 到 `{"progress": 1.0, "joined": true, "overshoot_width_factor": 0.12}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：速度连续承接自中缝内侧拖拽手势。

## 无障碍

基于 Compose animate，缩放为 0 时直接触达 p=1 切整盘。

## 性能（静态分析，无 FPS 或内存实测）

复用单一渲染层，零位图复制与零逐帧重测。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitJoinMotion.kt:71` — `SplitJoin spring`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitJoinMotion.kt#L71)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitJoinMotion.kt:40` — `SplitJoin overshoot 0.12`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitJoinMotion.kt#L40)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt:52` — `JOIN_GAP_FRACTION`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt#L52)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt:55` — `JOIN_TRAVEL_FRACTION`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt#L55)
