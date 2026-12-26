# colors

Token Monitor 采用 **5 槽可定制接口色 + 自动亮度翻转表面 + 独立状态语义层** 的三层色彩体系（`TM1`/`TM2` 主题分享码可无损编解码）。

## 主题预设与表面自适应

- **Classic 默认（`:root`）**：`bg: #303438`（`--glass-rgb: 48, 52, 56`、`--glass-alpha: 0.68`）、`text: #eef5fb`、`muted: #a3adbb`、`accent: #b7ead4`、`chart: #73bdf5`；次级可读文本由 `--readable-muted: color-mix(in srgb, var(--muted) 78%, var(--text))` 提升对比度。
- **Light 预设**：`bg: #ffffff`、`text/accent: #1f1e1c`、`muted: #54524e`，去色相防止 Liquid Glass 偏黄；浅底依据 Rec.601 感知亮度 `(0.299r + 0.587g + 0.114b)/255 > 0.6` 自动翻转 `--overlay-rgb`/`--line-rgb`/`--panel-rgb`，并切换语义成功色为高对比深绿 `#18794e`。
- **Dark 预设**：`bg: #121212`、`text/accent: #ecebe8`、`muted: #a3a19f`，卡片表面 `--panel-rgb: 30, 30, 30` 以亮度抬升替代重阴影。

## 语义色、热力阶与高对比降级

- `--success`（深 `#b7ead4` / 浅 `#18794e`）、`--blue`（`rgb(115, 189, 245)`）、`--orange`（`#f4a073`）、`--purple`（`#b394f4`）、`--yellow`（`#f1d973`）、`--red`（`#f47788`）。
- 热力图 4 级色阶 `--chart-heat-{1..4}-rgb` 在自定义图表色时按 `tint = (level - 1) * 0.18` 向白色线性插值生成。
- 系统高对比度（`html.native-high-contrast`）强制 `--line-alpha: 0.28` / `--line-strong-alpha: 0.48`；降透明（`native-reduced-transparency` / `native-material-opaque`）撤除全部 `backdrop-filter` 回退纯色。
- 70+ 第三方 AI 厂商配色位于 `vendorPresentation.js`（带暗面抬升 `widgetColor` 与 `widgetInk`，默认回退 `#6ab4f0`），仅作语义映射参考，商标归原权利人所有。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`src/electron/renderer/styles.css:80` — `:root --readable-muted`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L80)
- [`src/electron/renderer/themePresets.js:92` — `LIGHT_SUCCESS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/themePresets.js#L92)
- [`src/electron/renderer/themePresets.js:57` — `THEME_PRESETS[dark]`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/themePresets.js#L57)
- [`src/electron/renderer/styles.css:296` — `html.native-high-contrast --line-alpha`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L296)
- [`src/shared/vendorPresentation.js:127` — `DEFAULT_VENDOR_COLOR`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/shared/vendorPresentation.js#L127)
