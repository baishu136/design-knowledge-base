# typography

`AppFonts` 提供四槽位自定义字体（键面/角标/候选/注释），内建 `ChaiPUA-0.2.7-snow.ttf`（五笔字根）与 `cyime_han_ext.ttf`（遍黑体扩展生僻字）；根层将系统 `fontScale` 锁为 `1.0f` 防撑爆网格，由输入法内建缩放控制。

键面基准主字 `18.sp`，大屏按 `1f..1.5f`（量化至 1/8 步长）缩放，长文本按字符宽系数自动缩字；玻璃模式角标不透明度下限保护 `0.75f`。候选词默认 `19sp`（可调 `12..44sp`），超过 `22sp` 整条候选栏通过局部 `LocalDensity` 等比撑高。实时字幕提供适老化五档字号 `[16, 20, 24, 32, 44]sp`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/Fonts.kt:22` — `CHAI_PUA_FONT`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/Fonts.kt#L22)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardKeyMetrics.kt:13` — `LabelSize`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardKeyMetrics.kt#L13)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBarScale.kt:56` — `CANDIDATE_TEXT_SIZE_MAX_SP`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBarScale.kt#L56)
- [`app/src/main/java/com/kingzcheung/xime/settings/SettingsPreferences.kt:2142` — `DEFAULT_CANDIDATE_TEXT_SIZE`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/settings/SettingsPreferences.kt#L2142)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt:129` — `GLASS_HINT_ALPHA`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt#L129)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionController.kt:1306` — `FONT_SP`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionController.kt#L1306)
