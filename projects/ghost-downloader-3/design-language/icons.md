# icons

主图标复用 QFW `FluentIcon`（经软分叉二进制 `resource.rcc` + 单层 LRU SVG 缓存加载），另在 `IconLabelBase._iconCache` 按主题缓存 `QPixmap` 降低任务行重绘成本。托盘“仪表盘”通过 `GhostIcon` 按 `CompositionMode_SourceIn` 动态着色；macOS 状态栏采用 16px 模板图标配原生 SF Symbols；任务图标实时读取 `QFileIconProvider` 系统文件关联（48×48 / 16×16）；轨道开关未选中图标统一降灰 `#808080`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/view/shell/tray.py:17` — `GhostIcon`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/shell/tray.py#L17)
- [`app/view/components/labels.py:45` — `IconLabelBase._iconCache`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/labels.py#L45)
- [`app/view/shell/mac_status_item.py:63` — `MacStatusItem`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/shell/mac_status_item.py#L63)
- [`app/view/components/track_bar.py:31` — `TrackButton._drawIcon`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/track_bar.py#L31)
