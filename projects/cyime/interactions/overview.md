# overview

- **统一键角手势路由**：角标归属随滑行/手写开关自动在「键内上/下滑放大预览」与「长按胶囊选项」间重分配，保证画出来的角标一定打得到。
- **空格超级键与底部留白**：空格集上屏、光标滑动、长按语音双锁磁吸与 1.2s 语言切换闪示于一身；底部留白支持横滑移光标与原地 1000ms 蓄力进扩选。
- **分厂商触觉与异步防卡顿音效**：独立高优线程播放 WAV（含实录紫薇轴），超时 `150ms` 自动丢弃旧音，连删掐断前声并 100ms 节流振动；精细适配三星/vivo/华为/标准线性马达。
- **无障碍**：全控件补齐语义与自定义动作、支持手柄分层焦点导航、听障离线字幕提供说话人色点与呼名振动。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyCorners.kt:15` — `CornerRoute`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyCorners.kt#L15)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceLanguageFlash.kt:17` — `HOLD_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceLanguageFlash.kt#L17)
- [`app/src/main/java/com/kingzcheung/xime/service/FeedbackManager.kt:167` — `STALE_SOUND_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/service/FeedbackManager.kt#L167)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/BottomLiftFeel.kt:4` — `BOTTOM_LIFT_SELECT_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/BottomLiftFeel.kt#L4)
