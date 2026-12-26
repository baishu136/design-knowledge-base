# overview

## 进程隔离与渲染器组织

- **渲染器共享与内存纪律**：桌面窗口通过 Chromium `process-per-site` 共享渲染器，启用 `--max-semi-space-size=8 --expose-gc` 控制堆内存；采集、归档与网络请求隔离于 `usageWorker.js` 独立进程。
- **无重载气泡迁移**：Windows 悬浮气泡折叠/展开通过把同一 `WebContentsView` 在 `BaseWindow` 宿主间迁移完成，迁移前快照焦点与滚动位置（含 `0` 值）并在绘制前恢复。
- **单向不可变快照发布**：`statsPublisher.js` + `statsDelivery.mts` 使用统一快照 ID 向各窗口按需推送投影（隐藏窗跳过全量渲染），Live Rate 走独立高频通道。
- **双端纯函数与跨平台材质桥**：`themePresets.js`、`fontSettings.js`、`motionPreference.js`、`edgeDock/shapes.js` 均采用 UMD/IIFE 双端暴露，既服务 Electron 主进程与浏览器渲染，也可脱离 Electron 直接跑 `node:test`；原生玻璃与非激活点击分别通过 macOS `koffi`/AppKit 与 Windows `DockBackdrop.exe`（Direct2D + WinRT `HostBackdropBrush`）实现。
- **安全边界**：渲染器默认拒绝访问原始凭证；内置插件运行在独立无 Node 集成渲染视图与单一按需宿主进程中。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`docs/architecture/desktop.md:9` — `desktop architecture overview`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/docs/architecture/desktop.md#L9)
- [`src/electron/renderer/edgeDock/shapes.js:31` — `railCommands`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/edgeDock/shapes.js#L31)
- [`src/electron/windowsBackdropMode.js:20` — `Win11 Mica threshold`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/windowsBackdropMode.js#L20)
- [`src/electron/onboardingWindow.mts:27` — `ONBOARDING_CORNER_RADIUS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/onboardingWindow.mts#L27)
