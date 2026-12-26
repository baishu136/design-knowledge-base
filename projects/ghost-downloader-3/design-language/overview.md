# overview

Ghost Downloader 3 桌面端采用 Windows 11 Fluent Design 任务工作台骨架（基于作者窄改造软分叉 `pyside6-fluent-widgets 1.11.3.6`），在 Windows、macOS、Linux 三端保持统一交互结构的同时分别补齐原生窗口材质与系统托盘/进度桥接。

**设计特征**：
1. **高密度任务行**：`60px` 定高卡片配贴底 `4px` 进度条与右侧多态图标操作栏，无冗余装饰背景图。
2. **动态系统强调色**：不硬编码品牌主色，启动及系统色板变更时实时同步 OS 强调色。
3. **非打扰后台工作流**：主窗口支持关闭即销毁释放内存（`WA_DeleteOnClose`），后台通过不抢焦的右下角亚克力弹出栈承接进度与交互。

**平台边界**：仓内 `android/` 目录为独立 Kotlin + Jetpack Compose + Material 3 Expressive 原生客户端（仅通过 Chaquopy 共用 Python 引擎），本条目以桌面 Qt/Fluent 体系为主轴，不混写 Android Token。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`pyproject.toml:3` — `version`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/pyproject.toml#L3)
- [`app/view/windows/main_window.py:83` — `MainWindow`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/main_window.py#L83)
- [`app/view/cards/task_cards.py:153` — `TaskCard.ROW_HEIGHT`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/cards/task_cards.py#L153)
- [`docs/adr/0038-fork-qfluentwidgets-for-memory-and-startup.md:7` — `QFW soft fork principles`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/docs/adr/0038-fork-qfluentwidgets-for-memory-and-startup.md#L7)
- [`android/app/src/main/java/com/xychr/ghostdownloader/ui/theme/Theme.kt:16` — `Android AppTheme easing`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/android/app/src/main/java/com/xychr/ghostdownloader/ui/theme/Theme.kt#L16)
