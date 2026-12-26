# layout

支持固定、悬浮、分体三态键盘形态：
- **固定态**：支持宽度/偏移与单手侧栏（`220ms` 换边），平板顶边上拉可脱壳变悬浮；
- **悬浮态**：全屏透明宿主上的独立卡片，零重组拖拽、四角亮标缩放、`±90°` 绕心旋转（`4°` 吸附、12 横带近似斜边可触区）、贴底 `400ms` 形变回归；
- **分体态**：屏宽 `>= 600dp` 或折叠屏竖折痕启用，中缝 `5%..60%` 可调，采用 `BlendMode.Clear` 挖空底色并让出真实窗口触摸与模糊窗。
实时字幕浮条横屏占 `70%` 居中、竖屏满宽，静音时缩为右下角 `QuietPill` 胶囊释放触摸。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt:130` — `FloatingKeyboardContainer`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt#L130)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingRotation.kt:10` — `FLOATING_ROTATION_SNAP_DEGREES`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingRotation.kt#L10)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt:69` — `MIN_SCREEN_WIDTH_DP`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt#L69)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionBarWindow.kt:18` — `LANDSCAPE_SHARE`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionBarWindow.kt#L18)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionBarWindow.kt:23` — `TOP_SAFE_MARGIN_DP`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionBarWindow.kt#L23)
