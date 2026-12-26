# overview

## 三态减动与无障碍纪律

- `motionPreference.js` 定义 `system` / `on` / `off` 三态 `reduceMotion`，CSS 侧统一以 `:root[data-reduce-motion="on"]` 与 `@media (prefers-reduced-motion: reduce) { :root:not([data-reduce-motion="off"]) ... }` 双守卫覆盖（`styles.css` 86 处、`dashboard.css` 17 处、`onboarding.css` 13 处）；JS 动效引擎均注入 `reducedMotion()` 回调直达终态。
- 禁用 `button:focus` 默认轮廓的同时，为全部交互控件显式提供高对比 `:focus-visible` 焦点环（主控件 `2px` 强调色、Notch `2px var(--blue)`）。
- 趋势图支持 `ArrowLeft/ArrowRight/Home/End` 键盘巡检与 `aria-live="polite"`；自定义选择器支持完整 ARIA combobox、方向键、PageUp/Down、Home/End 与 `700ms` 前缀键入检索。

## 非激活悬浮、手势滤波与全局快捷键

- Edge Dock 与 Notch 全程以非激活悬浮窗运行，点击交互直达渲染器而不抢夺当前 IDE/终端焦点；静默 Notch 穿透鼠标事件。
- Notch 滚轮切页内置 Lethargy 惯性滤波（`250ms` 间隔、`24pt` 距离门槛、`4pt` 反转与 `0.5` 衰减），过滤触控板余震防止连续误翻页。
- `windowShortcut.js` 以 `CommandOrControl`/`Alt` 跨平台存储快捷键，按系统格式化为 `Cmd/Option` 或 `Ctrl/Alt`，支持 `Escape` 取消、`Backspace/Delete` 清空。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`src/electron/motionPreference.js:16` — `shouldReduceMotion`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/motionPreference.js#L16)
- [`src/electron/notch/controller.js:31` — `SCROLL_GESTURE_GAP_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/controller.js#L31)
- [`src/electron/renderer/selectControl.js:504` — `typeahead timeout`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/selectControl.js#L504)
- [`src/electron/renderer/styles.css:4239` — `.select-control-trigger:focus-visible`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L4239)
- [`src/electron/windowShortcut.js:112` — `formatWindowToggleShortcut`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/windowShortcut.js#L112)
