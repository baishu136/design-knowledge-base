# 实现原理

QVariantAnimation 2000ms 将 t 从 0 推到 2：前半 t<=1 弧长 180*t、起点 450*t；后半 t>1 起点 450+630*(t-1)、弧长 180*(2-t) 收尾；禁用与按压沿用 WinUI 3 透明度 0.3628 / 0.786。

## 生命周期与快速触发

收到 0<progress<100 立即停表切确定弧；再次点击取消安装传 None 解锁宽度；hideEvent 门控停机、showEvent 恢复。

## 框架无关行为

输入：InstallButton.setProgress(progress) 传入 0 或 >=100 且按钮可见。

状态从 `{"t": 0.0, "span_deg": 0}` 到 `{"t": 2.0, "phase1_peak_span_deg": 180, "determinate_span": "-progress/100 * 360"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未检查减动开关；宿主动态更新 ToolTip 为“取消安装”并在旁文播报精确百分比。

## 性能（静态分析，无 FPS 或内存实测）

极小 16px 脏矩形纯向量绘制，隐藏自动停机零后台空转。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/view/components/install_button.py:19` — `InstallButton spin duration`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/install_button.py#L19)
- [`app/view/components/install_button.py:7` — `InstallButton RING_SIZE`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/install_button.py#L7)
- [`app/view/components/install_button.py:58` — `InstallButton disabled opacity`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/install_button.py#L58)
- [`app/view/components/install_button.py:83` — `InstallButton phase2 formula`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/install_button.py#L83)
