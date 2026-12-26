# layout

## 多形态窗口尺寸契约

- **主悬浮小组件（Widget）**：默认 `340×650`（最小 `240×140`，最大 `1200×1400`）。
- **宽屏仪表盘（Dashboard）**：默认 `1180×760`（最小 `720×520`），内容区最大 `1380px`，主视觉双栏 `minmax(0, 1.85fr) minmax(292px, 0.95fr)`。
- **Onboarding 引导窗**：不可缩放 `680×520`，圆角 `20px`。
- **悬浮气泡**：收缩拉手 `18×34`（下限 `12×32`），按窗口中心线自动吸附屏幕左右缘。
- **Edge Dock**：逻辑宽 `64px`、凹肩 `28px`、普通格 `70px`（紧凑 `54px`）、气泡详情卡 `280px + 12px tail`，支持 `0.75–1.5` 缩放及超工作区二分压缩拟合。
- **macOS Notch**：展开 `640×240pt`（高受 `min(480, usableHeight*0.382)` 约束），摄像头双耳等宽留 `4pt` 间隙，悬停微扩 `10×5pt`。

## 响应式断点与高 DPI 防漂移

- **Widget 极窄断点**：`<= 300px` 压缩排行卡片；`<= 270px` 隐藏 Recap 粒子画布；`<= 239px && height >= 134px` 周期 Tab 下移为 3 列网格并改用边框指示；`<= 239px && height < 134px` 隐标题保留 `12px` 无框抓手。
- **Dashboard 断点**：`<= 960px` 双栏全堆叠单列；`<= 900px` / `<= 840px` 折叠订阅与次级列；`<= 800px` 顶栏 Tab 收紧至 `7px`。
- **分数 DPI 防膨胀**：`windowState.js` 以 `BOUNDS_ROUNDING_DIP = 4` 防止 125%/150% 缩放下 `getBounds()` 舍入误差累积导致窗口越开越大。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`src/electron/main.js:533` — `DEFAULT_WINDOW`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/main.js#L533)
- [`src/electron/renderer/dashboard/dashboard.css:12` — `--dash-content-width`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/dashboard.css#L12)
- [`src/electron/edgeDock/geometry.js:14` — `EDGE_DOCK_METRICS.railWidth`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/edgeDock/geometry.js#L14)
- [`src/electron/notch/geometry.js:9` — `NOTCH_METRICS.openWidth`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/geometry.js#L9)
- [`src/electron/windowState.js:111` — `BOUNDS_ROUNDING_DIP`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/windowState.js#L111)
