# layout

主窗为 `MSFluentWindow` 左侧窄导航 + 标题栏居中自适应搜索框 + 懒创建 `stackedWidget`。任务页采用顶部过滤/限速/排序工具栏 + 虚拟视口手工绝对定位列表（上下缓冲 `VIEWPORT_BUFFER = 5` 条）+ 底部居中悬浮多选命令栏。

设置页首次进入先展示 `LoadingPage`（居中 56×56 `ProgressRing`）分帧构建所有内建与插件设置组，随后呈现左 `164px` 目录 + 右可折叠卡片组双栏。详情抽屉自右边缘滑入（最大 `592px`）；桌面 `PopupStack` 锚定主屏右下角自底向上排列，长驻任务卡沉底、短时通知叠顶。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/view/windows/main_window.py:145` — `MainWindow nav layout`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/main_window.py#L145)
- [`app/view/windows/main_window.py:227` — `TitleBar search width`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/main_window.py#L227)
- [`app/view/pages/task_page.py:130` — `TaskPage.VIEWPORT_BUFFER`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/pages/task_page.py#L130)
- [`app/view/pages/setting_page.py:37` — `LoadingPage`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/pages/setting_page.py#L37)
- [`app/view/dialogs/task_drawer.py:467` — `TaskDrawer.slideEdge`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_drawer.py#L467)
- [`app/platform/desktop_notification.py:834` — `PopupStack._arrange`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L834)
