# 实现原理

单空节点 .spinner 借 ::before 与 ::after 生成对角双色块，@keyframes up 与 down 在 0%/25%/50%/75%/100% 反向执行 ±100% 平移；因过冲曲线作用于每对相邻关键帧之间，每个 600ms 步进末端都会独立回弹停顿。

## 生命周期与快速触发

无中断状态机；加载完毕卸载 DOM 或隐藏即停止，平滑离场需外层容器淡出。

## 框架无关行为

输入：元素挂载自动无限循环（纯 CSS @keyframes infinite）。

状态从 `{"before_translate_pct": [0, 0], "after_translate_pct": [0, 0]}` 到 `{"cycle_waypoints_pct": [[0, 0], [100, 0], [100, 100], [0, 100], [0, 0]]}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

空 div 缺乏读屏语义且无限循环无减动分支；生产须补 role="status"、sr-only 文案及 prefers-reduced-motion 静态/低频降级。

## 性能（静态分析，无 FPS 或内存实测）

100% 仅动画化百分比 transform，零重排零重绘，属轻量合成层动画；不可见或离屏时务必暂停或卸载。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`loaders/satyamchaudharydev_afraid-horse-51.html:6` — `.spinner --size`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/satyamchaudharydev_afraid-horse-51.html#L6)
- [`loaders/satyamchaudharydev_afraid-horse-51.html:7` — `.spinner custom properties`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/satyamchaudharydev_afraid-horse-51.html#L7)
- [`loaders/satyamchaudharydev_afraid-horse-51.html:22` — `.spinner::before up animation`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/satyamchaudharydev_afraid-horse-51.html#L22)
- [`loaders/satyamchaudharydev_afraid-horse-51.html:31` — `.spinner::after down animation`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/satyamchaudharydev_afraid-horse-51.html#L31)
- [`loaders/satyamchaudharydev_afraid-horse-51.html:34` — `@keyframes down`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/satyamchaudharydev_afraid-horse-51.html#L34)
- [`loaders/satyamchaudharydev_afraid-horse-51.html:52` — `@keyframes up`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/satyamchaudharydev_afraid-horse-51.html#L52)
