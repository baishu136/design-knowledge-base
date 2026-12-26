# 实现原理

每 16ms 执行 _displayProgress += diff * 0.25，误差 <0.5% 即 snap 停表；paintEvent 用 6px 圆角 QPainterPath 裁切底边绘制 3px 实色条；浮窗本体进退场委托外部 InfoBar 记为 null。

## 生命周期与快速触发

新进度无缝衔接；FAILED 立即停表满格红条；用户关闭置 _isDismissed 静默下载态，到达 READY/FAILED 重新唤出。

## 框架无关行为

输入：MainWindow._onUpdateChanged 推送 DOWNLOADING / READY 更新信息。

状态从 `{"display_progress_pct": 0.0}` 到 `{"display_progress_pct": "target (READY 100 / FAILED instant 100)"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未检查系统减动；标题文案同步显示精确百分比便于非颜色辨识。

## 性能（静态分析，无 FPS 或内存实测）

仅更新期间以 16ms 重绘单个轻量浮窗，收敛或关闭即停表。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/view/components/progress_toast.py:22` — `ProgressToast.BAR_HEIGHT`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L22)
- [`app/view/components/progress_toast.py:23` — `ProgressToast.CORNER_RADIUS`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L23)
- [`app/view/components/progress_toast.py:24` — `ProgressToast.FILL_EASING`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L24)
- [`app/view/components/progress_toast.py:151` — `ProgressToast snap 0.5`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L151)
- [`app/view/components/progress_toast.py:27` — `ProgressToast DOWNLOADING color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L27)
- [`app/view/components/progress_toast.py:29` — `ProgressToast FAILED color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/progress_toast.py#L29)
