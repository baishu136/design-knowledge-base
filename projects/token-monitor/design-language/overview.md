# overview

Token Monitor 桌面端（v0.114.0）是一套面向开发者常驻桌面的 **“精密仪表盘 + 光学玻璃（Optical Glass）”** 跨平台设计语言。全端 100% 零前端框架纯手工 HTML/CSS/JS 渲染，在主悬浮小组件（`340×650`）、宽屏 Dashboard（`1180×760`）、贴边凹弧 Edge Dock（`64px` 轨 + `280px` 气泡卡）、macOS 灵动刘海 Notch（`640×240`）与悬浮气泡（`18×34`）间共享同一套 CSS 变量与语义规则。

## 核心特征

- **去色相中性玻璃与语义解耦**：Light（`#ffffff`）与 Dark（`#121212`）预设刻意去色相，防止 macOS Liquid Glass 放大暖色调偏色；状态语义色（`--success`/`--blue`/`--orange`/`--yellow`/`--red`）独立于用户可自定义强调色与图表主色。
- **精密字体分工与零抖动读数**：小组件默认 `ui-monospace`、Dashboard 默认无衬线、核心数字使用 Display 字体栈；Windows 简繁汉字通过 `unicode-range` 单独映射不污染西文/数字；全渲染器共 127 处显式 `font-variant-numeric: tabular-nums`。
- **全局禁用原生 Tooltip 与非激活聚焦**：所有 Electron 表面禁止原生 `title` 属性以防窗体隐藏后残影，统一采用应用内浮层与 ARIA；Edge Dock 与 Notch 均采用非激活置顶窗口不抢夺 IDE 焦点。
- **三态减动治理**：`motionPreference.js` 提供 `system` / `on` / `off` 三态 `reduceMotion`，在 CSS 双选择器守卫与 JS 动画控制器中全面落地。

## 分析与子项目边界

分析：该设计语言最值得迁移的是“单源几何引擎 + 纯 Web 标准 API（WAAPI / Popover / Anchor Positioning / SVG Filter）+ 严格性能预算护栏”。仓内 `site/`（含 React Bits Commons Clause 光效图）、`native/macos/`（SwiftUI WidgetKit）、`src/agent/tui/`（Ink）与 `worker/` 属独立子工程，不混入主桌面 Token。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`package.json:4` — `version`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/package.json#L4)
- [`src/electron/renderer/styles.css:56` — `:root --glass-rgb`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L56)
- [`src/electron/renderer/themePresets.js:51` — `THEME_PRESETS[light]`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/themePresets.js#L51)
- [`src/electron/motionPreference.js:8` — `motionPreference VALUES`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/motionPreference.js#L8)
- [`src/shared/fontSettings.js:8` — `DEFAULT_INTERFACE_FONT`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/shared/fontSettings.js#L8)
