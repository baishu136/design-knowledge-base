# overview

CyIME 以三星键盘与 Gboard 为交互参照，确立了**「零阻塞打字响应 + 三态物理尺度自适应 + 真光学材质隔离」**三大核心原则：
1. **按下即响应，动画绝不挡输入**：`CyMotion` 明确将按下反馈定为 `INSTANT = 0`，动效只在 `graphicsLayer` 或 `DrawScope` 读取，不重组键帽、不改变命中热区，触摸提交从不等待动画结束。
2. **命中区与视觉区分离**：`pointerInput` 置于视觉内距 `padding` 之前，键格满铺零死区，键帽按 `KeyVisualPolicy` 内缩出清晰键缝。
3. **物理毫米尺度约束**：结合真实物理毫米（`KEYBOARD_MIN_ROW_MM = 6.0f`）与屏幕短边限制固定/悬浮/分体三态最小高度，保证手机、折叠屏与平板的可盲打键距。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt:31` — `CyMotion.INSTANT`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt#L31)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyVisualPolicy.kt:61` — `MaxGapFraction`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyVisualPolicy.kt#L61)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardGeometry.kt:90` — `KEYBOARD_MIN_ROW_MM`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardGeometry.kt#L90)
