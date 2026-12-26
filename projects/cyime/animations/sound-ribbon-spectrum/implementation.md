# 实现原理

能量高于 FLOOR=0.06 才经 sqrt 曲线抬升至半高 92%，上升按 exp(-ATTACK*dt) 快速响应、下降按 exp(-RELEASE*dt) 柔和托尾；完全静音自动停表避免空耗。

## 生命周期与快速触发

新音频帧直接覆盖目标包络，攻放滤波器天然连续不跳变。

## 框架无关行为

输入：点击切换模拟人声/齿音/爆破音或静音待机，观察频带能量衰减与静默零重绘休眠。

状态从 `{"bands": "flat floor"}` 到 `{"bands": "128-point mirrored ribbon"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

纯装饰性可视化，字幕文本承担全部可访问语义；减动模式下保持基准细线。

## 性能（静态分析，无 FPS 或内存实测）

单条闭环填充路径，低功耗设备轻松保持 30 Hz。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/caption/SoundRibbon.kt:22` — `SoundRibbon`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/caption/SoundRibbon.kt#L22)
