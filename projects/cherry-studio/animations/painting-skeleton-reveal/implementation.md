# 实现原理

基于图像离屏缩略像素计算每格平均 RGB 颜色，再用哈希噪声为最多 256 个方块分配不同淡出延迟，形成宛如马赛克融化般的丝滑揭示。演示使用本地实拍山景图。

## 生命周期与快速触发

重播或换图立即重置相位并重新采样当前图片。

## 框架无关行为

输入：点击“开始生图→显现”观察闪烁占位、色块取样与溶解揭幕，可随时重播。

状态从 `{"phase": "blinking-skeleton"}` 到 `{"phase": "revealed-photo"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

状态变更播报阶段文本；减动模式下跳过闪烁直接显现清晰图片。

## 性能（静态分析，无 FPS 或内存实测）

离屏采样仅执行一次，单 Canvas 绘制零节点爆炸。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/renderer/pages/paintings/components/PaintingSkeletonSurface.tsx:24` — `MAX_GRID_CELLS`](https://github.com/CherryHQ/cherry-studio/blob/1fa4611dbb5ad63a71de45b3086f9963d8ec29a0/src/renderer/pages/paintings/components/PaintingSkeletonSurface.tsx#L24)
