# spacing

候选栏基准高 `44dp`（大屏上限 `1.25x`），基准键高 `44dp`，按压气泡高 `50dp`，面板标准最小高 `244dp`（物理下限 `6.0mm`/行可放宽至 `160dp`，低于 `244dp` 悬浮键区整体 `0.5..1f` 等比缩放）。

布局族差异化视觉键缝：`Qwerty` `4.5/5.5dp`、`FourteenKey` `5/6dp`、`T9` `6/6dp`；「加宽按键」将横向缝乘 `2/3` 且缝占格总比硬上限 `0.2f`。键帽圆角四档：`ROUNDED` `8dp`、`ROUNDER` `12dp`、`SQUARE` `5dp`、`SHARP` `0dp`；卡片外圆角 `16dp`；实时字幕按钮 `56/64dp`、圆角 `16/24dp`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/src/main/java/com/kingzcheung/xime/keyboard/KeyboardDimensions.kt:11` — `KeyHeight`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/keyboard/KeyboardDimensions.kt#L11)
- [`app/src/main/java/com/kingzcheung/xime/keyboard/KeyboardDimensions.kt:13` — `BubbleHeightDown`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/keyboard/KeyboardDimensions.kt#L13)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBarScale.kt:10` — `CANDIDATE_BAR_BASE_HEIGHT_DP`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBarScale.kt#L10)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardGeometry.kt:17` — `FLOATING_RESIZE_MIN_HEIGHT_DP`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardGeometry.kt#L17)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyVisualPolicy.kt:31` — `Qwerty gaps`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyVisualPolicy.kt#L31)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyVisualPolicy.kt:49` — `T9 gaps`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyVisualPolicy.kt#L49)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyVisualPolicy.kt:75` — `WideKeysGapFactor`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyVisualPolicy.kt#L75)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/KeyShape.kt:37` — `ROUNDER_RADIUS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/KeyShape.kt#L37)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt:95` — `FloatingKeyboardCardCorner`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt#L95)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionStyle.kt:48` — `PanelCorner`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionStyle.kt#L48)
