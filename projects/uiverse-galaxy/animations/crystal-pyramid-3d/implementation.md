# 实现原理

容器开启 transform-style: preserve-3d 并倾斜 rotateX(-20deg)，4 个三角 clip-path 面片以 center top 为原点分别绕 Z/X 轴旋转 ±30°，辅以 conic-gradient 与底部 translateZ(-40px) blur(12px) 阴影。

## 生命周期与快速触发

CSS animation-play-state 可瞬时冻结/恢复；减动模式下保持静止晶体姿态。

## 框架无关行为

输入：挂载即循环播放；可暂停或调速观察各面折角与虹彩渐变。

状态从 `{"rotateY_deg": 0}` 到 `{"rotateY_deg": 360}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

独立示例补充 role="status"、暂停按钮与 prefers-reduced-motion 静止回退。

## 性能（静态分析，无 FPS 或内存实测）

纯合成层 transform 自旋，阴影层仅单次模糊；避免在长列表内高密度堆叠。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`loaders/andrew-demchenk0_orange-monkey-2.html:26` — `pyramid-loader`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/andrew-demchenk0_orange-monkey-2.html#L26)
