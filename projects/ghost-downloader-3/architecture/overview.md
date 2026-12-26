# overview

- **去 Qt 的纯 Python 引擎 + `FeaturePack` 插件系统**：`app/signal.py` 提供纯 Python 弱引用信号使全部 `services`/`models` 与 13 个协议 `features/*_pack/` 脱离 PySide6，桌面与 Android 共用；每个功能包声明解析器、自定义卡片、详情标签与设置组。
- **双线程归属模型**：Qt 主线程负责状态与配置写回，守护线程 `CoroutineRunner`（`winloop`/`uvloop`）运行网络协程，结果经 `QTimer.singleShot(0, ...)` 回投主线程并随控件销毁自动取消在途任务。
- **桌面渲染优化**：① `FastScrollArea` 在滚动瞬间临时置 `WA_OpaquePaintEvent` 实现整物理像素位图平移，仅重绘新露条带；② Win 高刷屏通过 `Qt6Core.dll` 私有符号 `QUnifiedTimer::setTimingInterval` 解除 60FPS 锁；③ 退托盘销毁主窗清缓存并调 `EmptyWorkingSet`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/models/pack.py:273` — `FeaturePack`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/models/pack.py#L273)
- [`app/services/coroutine_runner.py:15` — `CoroutineRunner`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/services/coroutine_runner.py#L15)
- [`app/signal.py:8` — `Signal`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/signal.py#L8)
- [`app/platform/windows.py:56` — `setAnimationFrameRate`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/windows.py#L56)
- [`app/view/components/scroll_area.py:61` — `WA_OpaquePaintEvent`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/scroll_area.py#L61)
- [`Ghost-Downloader-3.py:124` — `onWindowDestroyed cleanup`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/Ghost-Downloader-3.py#L124)
