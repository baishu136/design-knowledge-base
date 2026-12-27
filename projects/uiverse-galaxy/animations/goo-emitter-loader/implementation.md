# 实现原理

高斯模糊叠合矩阵高斜率 alpha 阈值化重塑等值面边缘，五枚子球每 0.2 s 错峰出发与中心脉冲共振。

## 生命周期与快速触发

CSS 状态/播放控制可即时中断并重定向。

## 框架无关行为

输入：挂载即循环；可暂停或拖动滑杆调节高斯粘滞半径。

状态从 `{"scale_center": 0}` 到 `{"scale_center": 1.8}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

独立重写补齐键盘聚焦环、语义标签与 prefers-reduced-motion 降级。

## 性能（静态分析，无 FPS 或内存实测）

优先合成层 transform/opacity；SVG 滤镜建议小画幅单实例使用。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`loaders/Nawsome_terrible-dog-7.html:13` — `filter#goo`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/Nawsome_terrible-dog-7.html#L13)
