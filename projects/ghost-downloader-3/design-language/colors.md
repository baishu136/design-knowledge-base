# colors

全局强调色动态取自操作系统（Windows 读 `QPalette.Highlight`，macOS/Linux 读 `QPalette.Accent`），并监听 `ApplicationPaletteChange` 热同步 `setThemeColor`。明暗模式监听 Qt `colorSchemeChanged`，Windows Mica 切色时延迟刷新 DWM 材质避免闪烁。

**项目显式语义色对（浅色 / 深色）**：
- **暂停/警告琥珀**：`#9D5D00` / `#FCE100`（进度条与更新浮窗），横幅底 `rgb(255,244,206)` / `rgb(67,53,25)`；
- **成功/校验匹配绿**：`#0F7B0F` / `#6CCB5F`（更新就绪与校验比对框），OOBE 徽章 `#E8F5E9/#0F7B46` 与 `#1A3A1A/#4ADE80`；
- **错误/失败珊瑚红**：`#C42B1C` / `#FF99A4`；
- **卡片半透明表面与分割线**：设置组 `rgba(255,255,255,170)` / `rgba(255,255,255,13)`；1px 细线 `rgba(0,0,0,24)` / `rgba(0,0,0,96)`；富文本内建 5 类 GitHub Alerts 色板。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/startup.py:53` — `setupThemeColor`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/startup.py#L53)
- [`app/platform/application.py:99` — `ApplicationPaletteChange`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/application.py#L99)
- [`features/http_pack/cards.py:64` — `SegmentedProgressBar paused color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L64)
- [`features/http_pack/cards.py:66` — `SegmentedProgressBar error color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L66)
- [`app/view/components/progress_toast.py:27` — `ProgressToast DOWNLOADING color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L27)
- [`app/view/components/progress_toast.py:29` — `ProgressToast FAILED color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L29)
- [`app/view/dialogs/task_drawer.py:39` — `MATCH_COLORS`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_drawer.py#L39)
- [`app/view/components/setting_card_group.py:241` — `CollapsibleSettingCardGroup bg`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L241)
- [`app/view/components/banners.py:20` — `WarningBanner dark`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/banners.py#L20)
- [`app/view/components/markdown_viewer.py:23` — `ALERT_SPECS`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/markdown_viewer.py#L23)
- [`app/view/windows/oobe_window.py:51` — `NEUTRAL_CHIP_COLORS`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/oobe_window.py#L51)
- [`app/view/windows/oobe_window.py:52` — `SUCCESS_CHIP_COLORS`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/oobe_window.py#L52)
