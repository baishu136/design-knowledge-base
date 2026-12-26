# overview

- **95%+ Compose + 7 处受控原生 View 边界**：键盘、面板、候选栏、字幕与设置均用 Compose；仅根触摸拦截容器、窗口模糊子窗、`rootView.overlay` 按压浮标、直启锁屏密码、手写笔低延迟墨迹、OCR 相机预览与工具表单 `EditText` 使用原生 View。
- **单线程 FIFO 引擎与四进程隔离**：专用线程 `"key-process"` 经无界 `Channel` 串行驱动 Rime JNI；语音（`:asr`）、ONNX 手写/联想（`:inference`）、拍照识字（`:ocr`）各占独立进程隔离崩溃与内存。
- **激进后台省电**：键盘隐藏 `1500ms` 后主动将 `LifecycleRegistry` 降至 `CREATED` 停 Compose 帧钟；模糊子窗 `park()` 复用省去 ~145ms 重建开销；实时字幕锁 `33ms`（30Hz），动态背景自适应放慢至 `50..400ms`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/src/main/java/com/kingzcheung/xime/rime/InputCommandQueue.kt:19` — `InputCommandQueue`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/rime/InputCommandQueue.kt#L19)
- [`app/src/main/java/com/kingzcheung/xime/service/XimeInputMethodService.kt:213` — `HIDDEN_QUIET_DELAY_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/service/XimeInputMethodService.kt#L213)
- [`app/src/main/java/com/kingzcheung/xime/service/ImeGlassBlurWindow.kt:199` — `ImeGlassBlurWindow.park`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/service/ImeGlassBlurWindow.kt#L199)
- [`app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionFrames.kt:15` — `CAPTION_TICK_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/CaptionFrames.kt#L15)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardBackgroundMotion.kt:89` — `MAX_FRAME_INTERVAL_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardBackgroundMotion.kt#L89)
