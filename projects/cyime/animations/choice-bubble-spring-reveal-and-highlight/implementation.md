# 实现原理

单次长按会话持有 4 个 Animatable，仅在 Canvas/Drawable 绘制期读值；snapshotFlow 格号变化直接发起新 animateTo 继承当前速度；松手淡透后多留 3 帧拆窗防退场闪屏。

## 生命周期与快速触发

淡出中按新键立即丢弃旧淡出瞬切新键浮标；提交只读实时手指坐标不受弹簧滞后影响。

## 框架无关行为

输入：长按超时展开、横滑跨越选项格或松手结束手势。

状态从 `{"reveal": 0.0, "scrim_progress": 0.0}` 到 `{"reveal": 1.0, "exit_alpha": 0.0, "clear_frames": 3}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：全连续手势驱动，下滑移出胶囊隐藏高亮圆盘松手取消。

## 无障碍

遵循 Compose 系统动画时长缩放。

## 性能（静态分析，无 FPS 或内存实测）

复用静态 Path/Paint 零逐帧 GC；普通按压走 rootView.overlay 免建弹窗窗口。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubbleOverlay.kt:116` — `ChoiceBubbleMotion`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubbleOverlay.kt#L116)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:58` — `CyMotion.MOVE_DAMPING`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L58)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:59` — `CyMotion.MOVE_STIFFNESS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L59)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:61` — `CyMotion.POP_DAMPING`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L61)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:62` — `CyMotion.POP_STIFFNESS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L62)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:41` — `CyMotion.EXIT_FAST`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L41)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubble.kt:88` — `PRESS_BUBBLE_RELEASE_DELAY_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubble.kt#L88)
