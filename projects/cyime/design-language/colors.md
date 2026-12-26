# colors

所有外观抽象为 `KeyboardColorScheme` 并在渲染期解析为不可变 `KeyboardPalette`（含 10 项语义槽位），同时驱动 Material 3 设置页。内置主题包括：iOS 渐变、黑白（深底纯黑 `#000000`/近黑键 `#1C1C1E`/功能键 `#29292B`）、Android 12+ 莫奈动态取色（深色功能键统一 `lerp(#30343C, accent, 0.30f)`）、薰衣草紫、柔和蓝、6 套 OKLCH 单色相阶梯主题，以及「我的图片」（默认遮罩 `0.72f`、上限 `0.9f`，缺省主色经 16×4 HSL 分桶提色）。

**对比度护栏**：非玻璃按下向字色混合 `0.14f`；玻璃模式强制运行 WCAG AA `4.5:1` 最坏背景（纯白/纯黑双端点）对比度校验 `FrostedGlassConfig.legibleOver`，不达标自动抬升底色与键帽不透明度。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardPalette.kt:58` — `softDarkKeyContainer`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardPalette.kt#L58)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardPalette.kt:59` — `softDarkKeyContainer lerp`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardPalette.kt#L59)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardPalette.kt:95` — `SoftBlue accentLight`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardPalette.kt#L95)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardPalette.kt:72` — `PureBlack keyBgDark`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardPalette.kt#L72)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/TonalThemes.kt:35` — `TonalThemes sakura`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/TonalThemes.kt#L35)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/DynamicThemes.kt:18` — `DynamicThemes`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/DynamicThemes.kt#L18)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CustomImageTheme.kt:36` — `OVERLAY_ALPHA`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CustomImageTheme.kt#L36)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt:132` — `GLASS_LABEL_CONTRAST`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt#L132)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt:10` — `PRESSED_KEY_TINT`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt#L10)
