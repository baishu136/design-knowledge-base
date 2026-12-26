# 实现原理

最大缩放 1.12 倍带来四周 6% 安全平移裕度；仅当最快速角点预计位移超过 0.5 px 才提交下一帧，否则把刷新间隔拉长至最高 400 ms；缩放尽头以 800 ms 淡入回起点避免倒放眩晕。

## 生命周期与快速触发

收起键盘冻结时间累加，重新弹出无缝续播，绝不跳帧。

## 框架无关行为

输入：选择运镜模式（放大/缩小/平移/轮换），观察实时缩放、平移坐标与省电帧间隔 HUD。

状态从 `{"scale": 1.0, "shift": 0}` 到 `{"scale": 1.12, "shift": 0.06}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

减动模式下锁死静止居中裁切，零后台帧调度。

## 性能（静态分析，无 FPS 或内存实测）

自适应帧率把慢速阶段功耗降至约 1/8；示例使用本地实拍/插画图片零外链。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardBackgroundMotion.kt:77` — `BackgroundMotionPath`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardBackgroundMotion.kt#L77)
