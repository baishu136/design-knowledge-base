# typography

## 三层字体栈与 Windows CJK 区间隔离

- **小组件/Edge Dock/Notch 界面字**：`ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace`，保证高密度数据对齐。
- **Dashboard 界面字**：`-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`。
- **显示字（核心读数与卡片标题）**：`-apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", sans-serif`。
- **汉字 `unicode-range` 隔离**：`styles.css` 定义 7 组纯 `local(...)` `@font-face`（Noto Sans SC/HK/TC、YaHei UI、JhengHei UI），限定 `U+3400-4DBF, U+4E00-9FFF, U+F900-FAFF, U+20000-2FFFF, U+30000-323AF`，使 Windows 中文显示清晰且绝不破坏拉丁字母与数字的等宽节奏。

## 字号缩放与 `tabular-nums`

- 根元素 `font-size: calc(16px * var(--ui-text-scale))` 响应三档预设：`standard: 1`、`larger: 1.1`、`largest: 1.2`。
- 小组件基准正文 `0.6875rem`（11px），Tab/辅助标签 `9px`，核心总量 `.total-number` 为 `clamp(30px, 11vw, 46px)`（字重 500、行高 1.05）；Notch 主数字 `40px`，配额数值随 2/3/4 窗口梯度收缩（`30px → 24px → 20px`）。
- 全渲染器 CSS 共 127 处显式 `font-variant-numeric: tabular-nums`，保障动态计数与数字滚轮零列宽抖动。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`src/shared/fontSettings.js:8` — `DEFAULT_INTERFACE_FONT`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/shared/fontSettings.js#L8)
- [`src/shared/fontSettings.js:9` — `DEFAULT_DASHBOARD_INTERFACE_FONT`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/shared/fontSettings.js#L9)
- [`src/shared/fontSettings.js:18` — `TEXT_SIZE_SCALES`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/shared/fontSettings.js#L18)
- [`src/electron/renderer/styles.css:208` — `body font-size`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L208)
- [`src/electron/renderer/styles.css:4665` — `.total-number font-size`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L4665)
