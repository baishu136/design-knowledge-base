# 实现原理

结合斜向矩阵漂移封面、基于半径距离差的正弦波衰减环与硬币投影压扁缩放，赋予空状态极强互动生命力。封面使用本地实景图。

## 生命周期与快速触发

多次点击可并发叠加最多 4 道涟漪环而不卡顿。

## 框架无关行为

输入：点击画布任意位置触发水波冲击波与硬币翻滚弹跳，或点重播完整入场。

状态从 `{"phase": "idle-drift"}` 到 `{"phase": "ripple-and-coin-bounce"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

提供按钮触发交互与空状态文字说明，减动模式下静止呈现。

## 性能（静态分析，无 FPS 或内存实测）

单 Canvas 绘制且限制并发波纹数，保证 60 FPS 流畅度。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/droiddeck/launcher/ui/EmptyLibrary.kt:67` — `RIPPLE_MS`](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/src/main/java/com/droiddeck/launcher/ui/EmptyLibrary.kt#L67)
