# 实现原理

使用实时正弦叠加波浪与阻尼晃动角速度，当目标进度突变时注入额外波幅并在液面上下绘制两层同位反相百分比文字实现高对比穿透效果。

## 生命周期与快速触发

连续调节进度直接累加能量并平滑收敛，无需中断重建。

## 框架无关行为

输入：拖动进度滑杆、点击预设档位或触发注水脉冲。

状态从 `{"progress": 0.55}` 到 `{"progress": "target [0, 1]"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

原生 range/按钮同步 aria-valuenow，减动模式下保持平整液面静止。

## 性能（静态分析，无 FPS 或内存实测）

Canvas 单层轻量波形裁剪，60 FPS 压力极低。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/index.html:461` — `#tide-progress`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L461)
