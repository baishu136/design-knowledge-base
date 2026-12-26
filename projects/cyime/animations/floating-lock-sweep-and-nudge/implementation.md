# 实现原理

全部在 drawWithCache/drawBehind 读 Animatable，用 PathMeasure 对称镜像绘双弧；贴底刻意用 withFrameMillis 实时帧计时，防止系统动画倍率扭曲手势确认时间。

## 生命周期与快速触发

扫掠中移出/多指按比例原路退回；角标淡出中按住即锁满 alpha=1；贴底上提立即取消。

## 框架无关行为

输入：底条长按锁定、锁定态误拖、贴底续顶或触碰四角亮标。

状态从 `{"sweep_progress": 0.0, "shake": 0.0, "dock_progress": 0.0}` 到 `{"sweep_progress": 1.0, "shake": 0.0, "dock_progress": 1.0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：Initial 轮旁观按下，仅锁定时消费后续事件；拖动期拉满高刷。

## 无障碍

底条提供 Button 角色、锁定状态描述与长按无障碍动作；锁边画在透明层外保辨识。

## 性能（静态分析，无 FPS 或内存实测）

drawWithCache 缓存半边圆角 Path 与 PathMeasure，零键区重组。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt:100` — `FLOATING_LOCK_HOLD_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt#L100)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt:102` — `FLOATING_UNLOCK_HOLD_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt#L102)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt:104` — `FLOATING_HOLD_QUIET_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt#L104)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt:173` — `FLOATING_LOCK_SHAKE_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt#L173)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingDockGesture.kt:34` — `FLOATING_DOCK_DURATION_MILLIS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingDockGesture.kt#L34)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardPositionHighlight.kt:27` — `POSITION_HIGHLIGHT_HOLD_MILLIS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardPositionHighlight.kt#L27)
