# 实现原理

通过 Qt @Property(float) underlineProgress 驱动 150ms OutCubic 补间，paintEvent 按比例绘制覆盖可见省略文本宽度的 1px 抗锯齿水平线。

## 生命周期与快速触发

进出切换 stop() 从实时进度平滑反向；点击切换成 LineEdit 触发 hideEvent 时强制归零，避免编辑结束残留半条线。

## 框架无关行为

输入：EditableLabel.enterEvent / leaveEvent。

状态从 `{"underline_progress": 0.0}` 到 `{"underline_progress": 1.0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未检查减动且未设键盘 FocusPolicy；迁移时应同时在 :focus-visible 下展现下划线。

## 性能（静态分析，无 FPS 或内存实测）

单条 1px 直线自绘，零布局重排，开销极低。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/view/components/labels.py:124` — `EditableLabel underline duration`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/labels.py#L124)
- [`app/view/components/labels.py:125` — `EditableLabel OutCubic`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/labels.py#L125)
- [`app/view/components/labels.py:191` — `EditableLabel baseline +2`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/labels.py#L191)
