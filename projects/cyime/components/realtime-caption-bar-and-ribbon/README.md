# CallCaptionBar 实时字幕浮条与对数梅尔声带（9506）

`cyime.component.realtime-caption-bar-and-ribbon` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9506) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

面向听障与老年人群，将周围人声、手机媒体与免提通话离线转为低抖动实时字幕，并辅以说话人色点与频谱声带。

## 结构

跨应用浮条 FullBar（74% 黑底、18dp 圆角、1–2 行 LazyColumn + 行首说话人色点与静默认领）↔ 静音自动收折右下角 QuietPill 胶囊；全屏页配套 ProgressiveText（LCS 纠错逐字揭示）与 SoundRibbon 128 点对称声带。

## 参数

横屏 70% 宽居中、竖屏满宽；五档字号 [16,20,24,32,44]sp；逐字淡入 180ms、纠错辉光 1000ms、追平窗 0.5s（7..60 字/s）；声带 ATTACK 32 / RELEASE 7 / FLOOR 0.06 / REACH 0.92；锁 33ms 帧钟。

## 交互状态

聆听出字、静音折叠胶囊、听筒/耳机路由提示、麦克风被占提示、暂停、说话人认领、竖向拖拽持久化定位。

## 输入、输出与状态

CallCaptionBar(controller, route, onDrag, onClose, floating)、SoundRibbon(bands, active, color)、ProgressiveText(segments, ...)。

## 反馈与生命周期

静音时 SoundRibbon 挂起于 snapshotFlow 彻底零唤醒；已稳定文字合并为单 Span 避免百级 Span 重排。

## 框架无关迁移

流式 ASR 字幕用 LCS 对齐二遍修正并合并已稳文本 Span 消抖动；持续频谱组件脱离 120Hz VSync 降频至数据源 30Hz 并在静音断帧。

## 最小用法（说明性片段，未编译）

```
CallCaptionBar(controller, route = route, onDrag = ::moveY, onClose = ::stop, floating = true)
```

## 限制

非免提听筒或耳机通话（系统音频路由权限限制，组件自动切提示态）。

## 源码

- [`app/src/main/java/com/kingzcheung/xime/ui/caption/CallCaptionBar.kt:77` — `CallCaptionBar`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/CallCaptionBar.kt#L77)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/SoundRibbon.kt:22` — `ATTACK`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/SoundRibbon.kt#L22)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/ProgressiveText.kt:41` — `CATCH_UP_S`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/ProgressiveText.kt#L41)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionBarWindow.kt:23` — `TOP_SAFE_MARGIN_DP`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionBarWindow.kt#L23)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionFrames.kt:15` — `CAPTION_TICK_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionFrames.kt#L15)
