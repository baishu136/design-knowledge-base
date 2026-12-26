# CyIME · 交互预览

[全部项目](../README.md) · [在线体验](https://baishu136.github.io/design-knowledge-base/previews/#cyime) · [离线打开](../index.html#cyime) · [项目知识库](../../projects/cyime/README.md)

点击名称或动图即可在线操作。GIF 录自本库独立 Web 演示，经过采样和停帧，不能用于判断原生时长。右侧提供说明及本地文件。

## 组件

| 在线体验 | 如何操作 | 资料 |
|---|---|---|
| [FloatingKeyboardContainer 三态自适应键盘容器（9501）](https://baishu136.github.io/design-knowledge-base/previews/#9501) | 切换固定/悬浮/分体三态；悬浮态拖动底条、按住底条 1000 ms 锁定（再按 500 ms 解锁），锁定时拖动触发 360 ms 拒拖抖动。 | [说明](../../projects/cyime/components/tri-state-floating-keyboard-container/README.md) · [文件](../../projects/cyime/components/tri-state-floating-keyboard-container/examples/demo.html) |
| [SwipeBubbleOverlay 双轨按键浮标与长按胶囊（9502）](https://baishu136.github.io/design-knowledge-base/previews/#9502) | 点击按键体验 60 ms 滞留 + 90 ms 淡出按压浮标；长按或点“展开长按胶囊”拖动选格，观察 0.7/1000 弹簧圆盘追踪。 | [说明](../../projects/cyime/components/key-choice-bubble-overlay/README.md) · [文件](../../projects/cyime/components/key-choice-bubble-overlay/examples/demo.html) |
| [CandidateBar 自适应候选栏与可重排工具栏（9503）](https://baishu136.github.io/design-knowledge-base/previews/#9503) | 在候选栏右拉越过 48 px 门槛展开更多候选，观察 0.5× 橡皮筋与 240/180 ms 向下揭幕（收起不挡下方按键）；支持字号自适应。 | [说明](../../projects/cyime/components/adaptive-candidate-bar/README.md) · [文件](../../projects/cyime/components/adaptive-candidate-bar/examples/demo.html) |
| [LiquidGlassKeycap 液态玻璃透镜与对比度自保键帽（9504）](https://baishu136.github.io/design-knowledge-base/previews/#9504) | 在彩色壁纸、纯白与纯黑最坏底图上切换三档 AGSL 等价液态玻璃折射与色散，按压键帽观察 1.35× 凸透镜高光与 WCAG 4.5:1 自动对比度补偿。 | [说明](../../projects/cyime/components/liquid-glass-material-keycap/README.md) · [文件](../../projects/cyime/components/liquid-glass-material-keycap/examples/demo.html) |
| [HandwritingCanvas 双墨迹压感手写板（9505）](https://baishu136.github.io/design-knowledge-base/previews/#9505) | 在画布内连续书写体验手指柔肩墨迹或模拟 S Pen 压感二次贝塞尔细分，切换透明纸观察反色护底与半屏/全屏展开。 | [说明](../../projects/cyime/components/dual-ink-handwriting-canvas/README.md) · [文件](../../projects/cyime/components/dual-ink-handwriting-canvas/examples/demo.html) |
| [CallCaptionBar 实时字幕浮条与对数梅尔声带（9506）](https://baishu136.github.io/design-knowledge-base/previews/#9506) | 模拟说话流式出字与二遍纠错高亮（强调色 1 秒渐稳），观察 30 Hz 对称频谱声带；静音时收折为右下角胶囊。 | [说明](../../projects/cyime/components/realtime-caption-bar-and-ribbon/README.md) · [文件](../../projects/cyime/components/realtime-caption-bar-and-ribbon/examples/demo.html) |

## 动画

| 动图预览 | 在线体验与操作 | 资料 |
|---|---|---|
| [![按键实测 Hermite 压弹与方形粒子炫光（9811） 的独立 Web 演示](9811.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9811) | [按键实测 Hermite 压弹与方形粒子炫光（9811）](https://baishu136.github.io/design-knowledge-base/previews/#9811)<br>按下任意键或点按钮，观察 235 ms 实测 15 帧 Hermite 压弹（最低 0.667、超调 1.052）、实时曲线示波器与 4 枚 500 ms 旋转光粒。 | [说明](../../projects/cyime/animations/keycap-hermite-press-glow/README.md) · [文件](../../projects/cyime/animations/keycap-hermite-press-glow/preview/demo.html) |
| [![键缝最短路光网脉冲与多态交互波纹（9812） 的独立 Web 演示](9812.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9812) | [键缝最短路光网脉冲与多态交互波纹（9812）](https://baishu136.github.io/design-knowledge-base/previews/#9812)<br>点击任意键或点按钮，观察底层键缝按严格网格通道向外扩散的 5 级硬边拖尾脉冲与交叉点加亮；回车触发 260 ms 全盘横扫。 | [说明](../../projects/cyime/animations/key-gap-light-network-pulse/README.md) · [文件](../../projects/cyime/animations/key-gap-light-network-pulse/preview/demo.html) |
| [![长按胶囊弹簧展开与跟手圆盘高亮（9813） 的独立 Web 演示](9813.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9813) | [长按胶囊弹簧展开与跟手圆盘高亮（9813）](https://baishu136.github.io/design-knowledge-base/previews/#9813)<br>点击按键或展开长按胶囊，观察 0.8/800 胶囊弹簧展开与 0.7/1000 高亮圆盘追踪。 | [说明](../../projects/cyime/animations/choice-bubble-spring-reveal-and-highlight/README.md) · [文件](../../projects/cyime/components/key-choice-bubble-overlay/examples/demo.html) |
| [![分体键盘吸合双半拉伸与合拢回弹（9814） 的独立 Web 演示](9814.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9814) | [分体键盘吸合双半拉伸与合拢回弹（9814）](https://baishu136.github.io/design-knowledge-base/previews/#9814)<br>拉窄中缝滑杆越过 8% 门槛或点击按钮，观察两半以 0.64/480 欠阻尼弹簧合拢并在触碰后 12% 轻压回弹。 | [说明](../../projects/cyime/animations/split-keyboard-join-spring/README.md) · [文件](../../projects/cyime/animations/split-keyboard-join-spring/preview/demo.html) |
| [![悬浮锁边双弧扫掠、拒拖抖动与贴底停靠（9815） 的独立 Web 演示](9815.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9815) | [悬浮锁边双弧扫掠、拒拖抖动与贴底停靠（9815）](https://baishu136.github.io/design-knowledge-base/previews/#9815)<br>切换悬浮态测试锁边扫掠与锁定误拖，观察 1000/500 ms 对称双弧与 360 ms 三周期拒拖横抖。 | [说明](../../projects/cyime/animations/floating-lock-sweep-and-nudge/README.md) · [文件](../../projects/cyime/components/tri-state-floating-keyboard-container/examples/demo.html) |
| [![空格语音双锁磁吸与底栏蓄力选字（9816） 的独立 Web 演示](9816.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9816) | [空格语音双锁磁吸与底栏蓄力选字（9816）](https://baishu136.github.io/design-knowledge-base/previews/#9816)<br>按住空格切出左右双锁并滑入锁区体验磁吸闪环，或按住底栏满 1000 ms 触发 0.45 弹性扩选。 | [说明](../../projects/cyime/animations/space-voice-lock-and-bottom-lift-charge/README.md) · [文件](../../projects/cyime/animations/space-voice-lock-and-bottom-lift-charge/preview/demo.html) |
| [![候选栏橡皮筋、高摩擦惯性与面板向下揭幕（9817） 的独立 Web 演示](9817.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9817) | [候选栏橡皮筋、高摩擦惯性与面板向下揭幕（9817）](https://baishu136.github.io/design-knowledge-base/previews/#9817)<br>拖动候选条尽头或切换揭幕面板，观察 0.5× 橡皮筋、150 ms 回弹与 240/180 ms 揭幕。 | [说明](../../projects/cyime/animations/candidate-rubberband-and-panel-curtain/README.md) · [文件](../../projects/cyime/components/adaptive-candidate-bar/examples/demo.html) |
