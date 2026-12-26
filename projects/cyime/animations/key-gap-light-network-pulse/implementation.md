# 实现原理

KeyGapLightField 懒构建键格拓扑图，单 LaunchedEffect 拉取 withFrameNanos 仅递增 stamp 重绘底层；5 级硬边实色块替代逐帧 Gradient，半透明键帽套用 EvenOdd 键缝裁切防透字。

## 生命周期与快速触发

超 8 脉冲 FIFO 淘汰最早项；长按移出/多指立即收框；事件全空立刻停帧钟。

## 框架无关行为

输入：按键 DOWN、长按描框、空格/回车上屏、移光标、切页与语音听写音量。

状态从 `{"lead_nanos": 8000000, "running": true}` 到 `{"active_events": 0, "running": false, "cursor_fade_ms": 120}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：全旁观不消费触摸，支持跨分体中缝连边。

## 无障碍

显式读 MotionDurationScale，缩放为 0 时完全不绘制、不唤醒帧钟。

## 性能（静态分析，无 FPS 或内存实测）

默认关闭零挂载；整像素对齐实色块，空闲态零 CPU。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGapLight.kt:131` — `GAP_LIGHT_WAVE_DP_PER_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGapLight.kt#L131)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGapLight.kt:132` — `GAP_LIGHT_RISE_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGapLight.kt#L132)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGapLight.kt:133` — `GAP_LIGHT_SWEEP_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGapLight.kt#L133)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/GapLightNet.kt:218` — `GAP_LIGHT_PRESS_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/GapLightNet.kt#L218)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/GapLightNet.kt:215` — `GAP_LIGHT_TAIL_STEPS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/GapLightNet.kt#L215)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/GapLightNet.kt:223` — `GAP_LIGHT_VOICE_GLIDE_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/GapLightNet.kt#L223)
