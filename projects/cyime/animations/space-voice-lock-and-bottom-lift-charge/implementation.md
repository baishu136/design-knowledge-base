# 实现原理

finger 仅在 drawBehind 读不重组；左右锁独立弹簧防换边打架；lockReady 为绘制、提示与松手三处唯一真源，杜绝视觉到位却未锁上。

## 生命周期与快速触发

滑向取消区或回退平滑反向；底栏蓄力中途横滑过 touchSlop 立即取消 1000ms 计时切光标移动。

## 框架无关行为

输入：空格长按开麦与滑入锁区，或底部留白按住 1000ms。

状态从 `{"lock_shown": 0.0, "charge": 0.0, "select": 0.0}` 到 `{"lock_shown": 1.0, "lock_magnet_dp": 8, "charge": 1.0, "select": 1.0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：锁区向外延伸至键区外沿防冲过头失锁，抬手防抖保留前一刻到位态。

## 无障碍

保留完整语义标签，纯视觉覆盖不劫持焦点。

## 性能（静态分析，无 FPS 或内存实测）

全量 drawBehind 矢量绘制，静息态早退零开销。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt:307` — `SPACE_VOICE_LOCK_FLASH_IN_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt#L307)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt:308` — `SPACE_VOICE_LOCK_FLASH_OUT_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt#L308)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt:191` — `voiceLock pop spring`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt#L191)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt:195` — `voiceLockLeft spring`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt#L195)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/BottomLiftFeel.kt:4` — `BOTTOM_LIFT_SELECT_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/BottomLiftFeel.kt#L4)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/BottomLiftCursorStrip.kt:84` — `bottomLift select spring`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/BottomLiftCursorStrip.kt#L84)
