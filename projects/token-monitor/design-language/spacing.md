# spacing

## 跨平台圆角与 Liquid Glass 胶囊化

- **主壳圆角**：macOS 新版/Linux `14px`（配 `clip-path: inset(0 round 14px)`），macOS 旧版 `10px`，Windows 11 `--windows-widget-radius: 8px`（禁 `clip-path` 避锯齿，方形玻璃回退 `0px`）；Onboarding 窗口 `20px`；悬浮气泡拉手 `17px`。
- **专用表面圆角**：Dashboard 卡片 `14px`；Edge Dock 轨 `20px` / 详情气泡 `18px`；Notch 展开 `40.5pt` / 静默 `12pt`。
- **Liquid Glass 胶囊覆写**：`html.native-liquid-glass` 下分段控件、Tab 与按钮自动切 `999px` 胶囊圆角，浮层圆角由 `7px` 升至 `14px`，并叠加上下双折射内高光 `--liquid-glass-specular`。

## 间距标尺与阴影防坑

- 小组件内边距 `12px 14px 14px`、`gap: 8px`；进度条高 `6px`（圆角 `3px`），上下文剩余微条 `3px`。
- Dashboard 最大宽 `1380px`、槽距 `22px`、卡片间距 `14px`。
- 主壳阴影 `0 22px 55px rgba(0, 0, 0, 0.36)` 在原生 Liquid Glass 激活时置 `none` 与透明底避免双重着色；主壳刻意不设 `backdrop-filter`，避免对透明窗口背后空像素浪费 GPU 模糊采样。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`src/electron/renderer/styles.css:227` — `.shell clip-path`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L227)
- [`src/electron/renderer/styles.css:303` — `html.is-windows --windows-widget-radius`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L303)
- [`src/electron/renderer/styles.css:229` — `.shell box-shadow`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L229)
- [`src/electron/renderer/styles.css:8490` — `--liquid-glass-specular`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L8490)
- [`src/electron/renderer/dashboard/dashboard.css:12` — `--dash-content-width`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/dashboard.css#L12)
