# SwipeBubbleOverlay 双轨按键浮标与长按胶囊（9502）

`cyime.component.key-choice-bubble-overlay` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9502) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

在不重组键盘行、不被卡片裁切的前提下提供零延迟单键按压浮标与 Gboard 三层视觉长按胶囊选择器。

## 结构

双轨架构：普通按压由 PressBubbleDrawable 挂入 rootView.overlay 零窗口开销绘制；长按用独立不可触 Popup 叠三层（键区轻暗遮罩 + 不透明抬升胶囊 + 实心主题强调圆盘与自动反色字）。

## 参数

主体高 50dp（自适应上限 1.5x）；单格宽 max(34dp, units*11+14)，贴边最低 22dp 并让默认项对准按键中心；普通字 16sp、选中 21sp；按压滞留 60ms、淡出 90ms。

## 交互状态

空闲、按压浮标、抬起滞留、快淡出、长按展开、横滑选格、下滑取消（selectedIndex<0 隐藏圆盘松手不输入）。

## 输入、输出与状态

共享 SwipeBubbleController(state, keyBounds, update)；KeyboardSwipeBubbleOverlay(controller, background, text, accent, keyboardWidth)。

## 反馈与生命周期

连打瞬间打断旧滞留切新键；长按松手淡至全透明后再留 3 帧拆窗，杜绝 Android 窗口退场闪烁。

## 框架无关迁移

高频单键浮标避开系统 Window 增删改走 Overlay Canvas；胶囊绘制与手指命中格共享同一几何函数；按 WCAG 亮度决定圆盘上字色。

## 最小用法（说明性片段，未编译）

```
KeyboardSwipeBubbleOverlay(controller, bg, fg, accent, keyboardWidthPx)
```

## 限制

需要松手后在菜单内二次点击的模态弹窗（此组件为松手即提交的瞬时菜单）。

## 源码

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubbleOverlay.kt:49` — `KeyboardSwipeBubbleOverlay`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubbleOverlay.kt#L49)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubble.kt:357` — `paintSwipeBubble`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubble.kt#L357)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/PressBubbleLayer.kt:89` — `PressBubbleDrawable`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/PressBubbleLayer.kt#L89)
- [`app/src/main/java/com/kingzcheung/xime/keyboard/KeyboardDimensions.kt:13` — `BubbleHeightDown`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/keyboard/KeyboardDimensions.kt#L13)
