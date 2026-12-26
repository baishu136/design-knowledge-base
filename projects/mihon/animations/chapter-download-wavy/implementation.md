# 实现原理

基于 Material3 Expressive CircularWavyProgressIndicator；振幅 0 与 0.6f 让用户在高速滚动列表中瞬间辨别活跃传输与排队项。

## 生命周期与快速触发

状态切换即时生效，确定进度平滑追踪目标值。

## 框架无关行为

输入：点击指示器在未下载→排队→下载中（波动）→已完成→错误间循环，或调节进度滑杆。

状态从 `{"state": "idle"}` 到 `{"state": "queue / downloading / done / error"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

提供明确状态文本与可点击切换；减动模式下保持平整圆弧无波动。

## 性能（静态分析，无 FPS 或内存实测）

列表行内轻量 26 dp 路径，避免过密行同时高速重绘。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/eu/kanade/presentation/manga/components/ChapterDownloadIndicator.kt:276` — `INDICATOR_AMPLITUDE`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/app/src/main/java/eu/kanade/presentation/manga/components/ChapterDownloadIndicator.kt#L276)
