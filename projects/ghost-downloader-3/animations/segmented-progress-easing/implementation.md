# 实现原理

每 16ms 执行 shown += (target - shown) * 0.25，过滤完成分块后经 _toMergedSpans() 排序合并重叠字节段，抗锯齿绘制 4px 圆角胶囊。

## 生命周期与快速触发

天然可中断：网络波动或分块窃取随时改写 target，指数追近无缝贴合，全部收敛自动停表。

## 框架无关行为

输入：TaskPage 每 1000ms 刷新调用 setValue() 启动 16ms 补间定时器。

状态从 `{"first_sample": "snap to target", "new_subworker": "sw.start", "existing": "previous shown"}` 到 `{"each_subworker": "sw.position (snap when diff <= 1 byte)"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未检查系统减动偏好；减动迁移时应停用定时器直接绘目标值。

## 性能（静态分析，无 FPS 或内存实测）

静态/暂停零开销；大量并发可见下载卡各自持有独立 16ms QTimer，高密度列表迁移宜合用共享帧时钟。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`features/http_pack/cards.py:14` — `SegmentedProgressBar.FILL_EASING`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L14)
- [`features/http_pack/cards.py:26` — `SegmentedProgressBar timer`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L26)
- [`features/http_pack/cards.py:40` — `SegmentedProgressBar step`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L40)
- [`app/view/cards/task_cards.py:563` — `TaskCard progress geometry`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/cards/task_cards.py#L563)
