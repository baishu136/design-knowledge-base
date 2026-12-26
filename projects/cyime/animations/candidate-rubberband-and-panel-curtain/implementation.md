# 实现原理

KeyboardPanelReveal 用 clipRect(bottom = h*p) + PanelCurtainShape(p) 在收起途中同步裁掉已露出下方的触摸拦截，用户刚关面板即可盲打按键；橡皮筋回弹遇新按下立刻 hold() 防点偏词。

## 生命周期与快速触发

回弹按下即停、松手续弹；面板开闭中途反向由 updateTransition 从实时进度折返。

## 框架无关行为

输入：候选条尽头外拉/甩动，或打开/关闭键盘覆盖面板。

状态从 `{"rubber_shown": 0.0, "panel_progress": 0.0, "panel_alpha": 0.5, "panel_translate_y_dp": -10}` 到 `{"rubber_shown": 0.0, "panel_progress": 1.0, "panel_alpha": 1.0, "panel_translate_y_dp": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：NestedScrollConnection + rubberBandDrag，越过阈值触发 TextHandleMove 触觉。

## 无障碍

提供展开/收回自定义无障碍动作，开闭面板同步更新手柄焦点层。

## 性能（静态分析，无 FPS 或内存实测）

纯 drawWithContent 裁切与 graphicsLayer 偏移，零布局重排与零 IME 窗口高度跳动。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidatePullGestures.kt:72` — `RubberBand.RELEASE_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidatePullGestures.kt#L72)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidatePullGestures.kt:75` — `PULL_RESISTANCE`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidatePullGestures.kt#L75)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateFling.kt:27` — `CANDIDATE_FLING_FRICTION`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateFling.kt#L27)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardPanelReveal.kt:86` — `KeyboardPanelReveal`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardPanelReveal.kt#L86)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:37` — `CyMotion.LONG`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L37)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:39` — `CyMotion.LONG_EXIT`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L39)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:48` — `CyMotion.EmphasizedDecelerate`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L48)
