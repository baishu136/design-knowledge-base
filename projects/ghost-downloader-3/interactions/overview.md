# overview

桌面端配备高频效率交互：全局 `Ctrl/Cmd+F` 聚焦搜索、`Ctrl/Cmd+A` 多选、`Delete` 批量删除、`Shift+Click` 范围多选、`Ctrl/Shift+Drag` 矩形框选（`BandSelector` 30ms 自动滚边）；支持双向拖放（拖入链接弹 `DropOverlay`，拖出已完成任务在 Win 调 Shell COM 带系统缩略图拖拽）；`ClipboardListener` 被动捕获链接并防自身复制回环。

**焦点与防误触**：弹出栈声明 `WindowDoesNotAcceptFocus` 绝不抢焦；虚拟列表回收卡片前先清子控件焦点防回滚；详情表格悬停行暂停每秒重排防点偏。

**减动与无障碍边界**：`Popup._animate` 在 Windows 显式读取 `SPI_GETCLIENTAREAANIMATION` 并在关闭系统动画时跳过补间，同时遵循 RTL 与 `SPI_GETMESSAGEDURATION`；但其余手写 Qt 动画未读系统减动开关，且桌面自绘控件缺少键盘焦点环与 `accessibleName`，迁移时须补齐。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/view/windows/main_window.py:246` — `Ctrl+F shortcut`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/main_window.py#L246)
- [`app/platform/desktop.py:275` — `startFileDrag`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop.py#L275)
- [`app/view/shell/clipboard_listener.py:6` — `ClipboardListener`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/shell/clipboard_listener.py#L6)
- [`app/platform/desktop_notification.py:539` — `Popup SPI_GETCLIENTAREAANIMATION`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L539)
- [`app/view/pages/task_page.py:687` — `TaskPage._unmountCard focus guard`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/pages/task_page.py#L687)
- [`app/view/components/band_selector.py:34` — `BandSelector timer`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/band_selector.py#L34)
