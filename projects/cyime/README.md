# cyime

基于 Rime 引擎的 Android 多形态离线中文输入法：固定/悬浮/分体三态自适应物理尺度、95%+ Compose 配受控原生覆盖层渲染管线、WCAG 4.5:1 自保玻璃与 AGSL 液态透镜材质、实测 Hermite 压弹/键缝光网与无障碍离线实时字幕。

分析版本：1.16.13 / main / `d989f28c0360387ee625e99d62989c4d8768835c`。2808 个文本源文件参与全仓候选扫描；1633 条词法命中不等于 1633 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#cyime) · [本项目预览清单](../../previews/cyime/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [FloatingKeyboardContainer 三态自适应键盘容器（9501）](components/tri-state-floating-keyboard-container/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9501) · [HTML 演示](components/tri-state-floating-keyboard-container/examples/demo.html)
- [SwipeBubbleOverlay 双轨按键浮标与长按胶囊（9502）](components/key-choice-bubble-overlay/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9502) · [HTML 演示](components/key-choice-bubble-overlay/examples/demo.html)
- [CandidateBar 自适应候选栏与可重排工具栏（9503）](components/adaptive-candidate-bar/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9503) · [HTML 演示](components/adaptive-candidate-bar/examples/demo.html)
- [LiquidGlassKeycap 液态玻璃透镜与对比度自保键帽（9504）](components/liquid-glass-material-keycap/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9504) · [HTML 演示](components/liquid-glass-material-keycap/examples/demo.html)
- [HandwritingCanvas 双墨迹压感手写板（9505）](components/dual-ink-handwriting-canvas/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9505) · [HTML 演示](components/dual-ink-handwriting-canvas/examples/demo.html)
- [CallCaptionBar 实时字幕浮条与对数梅尔声带（9506）](components/realtime-caption-bar-and-ribbon/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9506) · [HTML 演示](components/realtime-caption-bar-and-ribbon/examples/demo.html)

## 动画

- [按键实测 Hermite 压弹与方形粒子炫光（9811）](animations/keycap-hermite-press-glow/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9811) · [HTML 演示](animations/keycap-hermite-press-glow/preview/demo.html)
- [键缝最短路光网脉冲与多态交互波纹（9812）](animations/key-gap-light-network-pulse/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9812) · [HTML 演示](animations/key-gap-light-network-pulse/preview/demo.html)
- [长按胶囊弹簧展开与跟手圆盘高亮（9813）](animations/choice-bubble-spring-reveal-and-highlight/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9813) · [HTML 演示](components/key-choice-bubble-overlay/examples/demo.html)
- [分体键盘吸合双半拉伸与合拢回弹（9814）](animations/split-keyboard-join-spring/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9814) · [HTML 演示](animations/split-keyboard-join-spring/preview/demo.html)
- [悬浮锁边双弧扫掠、拒拖抖动与贴底停靠（9815）](animations/floating-lock-sweep-and-nudge/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9815) · [HTML 演示](components/tri-state-floating-keyboard-container/examples/demo.html)
- [空格语音双锁磁吸与底栏蓄力选字（9816）](animations/space-voice-lock-and-bottom-lift-charge/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9816) · [HTML 演示](animations/space-voice-lock-and-bottom-lift-charge/preview/demo.html)
- [候选栏橡皮筋、高摩擦惯性与面板向下揭幕（9817）](animations/candidate-rubberband-and-panel-curtain/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9817) · [HTML 演示](components/adaptive-candidate-bar/examples/demo.html)
- [自适应帧率键盘背景慢速运镜（9818）](animations/keyboard-background-motion/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9818) · [HTML 演示](animations/keyboard-background-motion/preview/demo.html)
- [32 频段梅尔镜像声带波形（9819）](animations/sound-ribbon-spectrum/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9819) · [HTML 演示](animations/sound-ribbon-spectrum/preview/demo.html)

## 完成边界

覆盖 CyIME 核心设计语言、32 条源码确认 Token、6 个高价值 UI 组件与 7 组标志性动画/物理手势；未在源码显式声明的 Compose 默认曲线/阻尼比严格标注 null。动态背景自适应帧距、蜂窝六边形键盘、实体键盘浮条、Visual Lab 编译器等保留在 BACKLOG。未编译运行 Android APK，全部条目为 source-verified 静态分析；HTML 演示为独立 Web 重写。
