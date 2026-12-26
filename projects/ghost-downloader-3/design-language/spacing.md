# spacing

主窗口最小/默认 `960×540`，OOBE 向导固定 `960×600`。标题栏居中搜索框宽 `clamp(200, width-300, 360)`。统一页面边距 `PAGE_MARGIN = 12px`，滚动条外置预留 `SCROLL_BAR_WIDTH = 13px` 保证内容与工具栏右缘齐平。

核心控件几何：任务卡片定高 `60px`（间距 `8px`，底条高 `4px` 缩进 `4px`）；草稿行 `35px`；设置目录宽 `164px`（项高 `32px`）；弹窗宽 `700px`（任务草稿）、`592px`（详情抽屉）、`364px`（弹出栈，内距 `16px`，堆叠间距 `8px`，屏边距 `12px`）。圆角按层次采用 `2px/4px/6px/8px/10px` 及半高全圆角。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/view/windows/main_window.py:129` — `MainWindow min size`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/main_window.py#L129)
- [`app/view/windows/oobe_window.py:46` — `OOBE fixed size`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/oobe_window.py#L46)
- [`app/view/components/scroll_area.py:44` — `PAGE_MARGIN`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/scroll_area.py#L44)
- [`app/view/components/scroll_area.py:43` — `SCROLL_BAR_WIDTH`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/scroll_area.py#L43)
- [`app/view/cards/task_cards.py:153` — `TaskCard.ROW_HEIGHT`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/cards/task_cards.py#L153)
- [`app/view/pages/task_page.py:129` — `TaskPage.ROW_SPACING`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/pages/task_page.py#L129)
- [`app/view/components/setting_card_group.py:333` — `SettingGroupNav.NAV_WIDTH`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L333)
- [`app/platform/desktop_notification.py:41` — `Popup.WIDTH`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L41)
- [`app/view/dialogs/task_draft.py:162` — `TaskDraftDialog width`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_draft.py#L162)
- [`app/view/dialogs/task_drawer.py:37` — `TaskDrawer.DRAWER_WIDTH`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_drawer.py#L37)
- [`app/view/components/range_slider.py:11` — `RangeSlider.HANDLE_SIZE`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/range_slider.py#L11)
- [`app/view/components/progress_toast.py:23` — `ProgressToast.CORNER_RADIUS`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L23)
