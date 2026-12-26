# FloatingKeyboardContainer 三态自适应键盘容器（9501）

`cyime.component.tri-state-floating-keyboard-container` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9501) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

统一托管固定、悬浮、分体三种键盘形态，覆盖单手侧栏、折叠屏对称避让、四角缩放、任意角旋转、贴底回归与锁定。

## 结构

BoxWithConstraints 宿主托管固定态（含单手侧栏与平板顶边上拉脱壳把手）或悬浮态（键区+底拖动条+外扩 8dp 四角亮标+锁边描线+停靠形变预览）；分体态经 BlendMode.Clear 挖空并让出中缝触摸与模糊。

## 参数

外圆角 16dp；单手换边 220ms；拖动条高 28dp（手机 16dp）；旋转 ±90°、吸附 4°；悬浮低于 244dp 键区 0.5..1f 等比缩放；分体最小屏宽 600dp。

## 交互状态

固定全宽/单手、悬浮可移、拖动中、贴底停靠蓄力（400ms）、长按锁定（1000/500ms）与误拖拒抖（360ms）、四角调尺寸、旋转态。

## 输入、输出与状态

输入 isFloatingMode/scaleFactor/offsetX/Y/rotationDegrees/dockTarget；输出 onDrag/onDragEnd/onDock/onUndock/onCornerResize/onCardPositioned。

## 反馈与生命周期

拖动期间仅在 Placement 阶段读本地位移零重组；松手一次性持久化并亮起四角；旋转态按 12 条横带近似可触 Region 避免斜边碎片卡顿。

## 框架无关迁移

将实时拖拽变换与持久化几何分离；旋转约束通过投影顶栏与底拖条保护点反解安全边界；分体中缝同步联动绘制、模糊分窗与触摸热区。

## 最小用法（说明性片段，未编译）

```
FloatingKeyboardContainer(isFloatingMode = true, rotationDegrees = 0f, onDock = { ... }) { KeyboardBody() }
```

## 限制

旋转态（|deg|>=0.05°）主动禁用四角缩放与贴底停靠；普通不可透传触摸的页面需另配透明宿主。

## 源码

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt:130` — `FloatingKeyboardContainer`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt#L130)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt:265` — `floatingLockOutline`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt#L265)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingRotation.kt:55` — `floatingRotatedOffsetBounds`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingRotation.kt#L55)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt:253` — `SplitKeyboardGap`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt#L253)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt:95` — `FloatingKeyboardCardCorner`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt#L95)
