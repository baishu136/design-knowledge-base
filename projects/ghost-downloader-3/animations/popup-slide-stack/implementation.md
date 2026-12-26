# 实现原理

每个 Popup 持有单条 QPropertyAnimation(b"pos") 与三组定制 BezierSpline 曲线；Windows >60Hz 屏通过修改 QUnifiedTimer 间隔解除 60FPS 动画锁。

## 生命周期与快速触发

每次启动先 moveAnimation.stop() 并从实时 pos 衔接新目标；按下拖动立即停动画交还指针；退场即设 WA_TransparentForMouseEvents 防二次拦截。

## 框架无关行为

输入：PopupStack.add() 入场、Popup.exit() 退场、队列坐标重排或右滑释放。

状态从 `{"enter_x": "targetX + 364 + 12", "move_or_exit": "current pos"}` 到 `{"enter_or_move": "targetPos", "exit_x": "targetX + 364 + 12", "dismiss_threshold": "offset > width / 3"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：单轴向右跟手拖动（左拖钳位 0）；释放 >width/3 提交关闭、(4, width/3] 走 250ms 回弹、<=4px 视作点击。

## 无障碍

Windows 每次播放前查询 SPI_GETCLIENTAREAANIMATION，禁用动画时直接 move() 并以 QTimer(0) 触发完成回调保持生命周期一致；Linux/macOS 未查询。

## 性能（静态分析，无 FPS 或内存实测）

顶层窗口位移不重排布局；Win10 实测 Accent Acrylic 移动掉帧故仅 Win11 启用亚克力，Win10 自动降级实色。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/platform/desktop_notification.py:41` — `Popup.WIDTH`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L41)
- [`app/platform/desktop_notification.py:43` — `Popup.SCREEN_MARGIN`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L43)
- [`app/platform/desktop_notification.py:52` — `Popup durations`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L52)
- [`app/platform/desktop_notification.py:61` — `Popup curves`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L61)
- [`app/platform/desktop_notification.py:539` — `Popup SPI_GETCLIENTAREAANIMATION`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L539)
- [`app/platform/desktop_notification.py:643` — `Popup swipe threshold`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L643)
- [`app/platform/windows.py:56` — `setAnimationFrameRate`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/windows.py#L56)
