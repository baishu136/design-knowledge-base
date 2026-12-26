# 实现原理

两阶段插值：v∈[0,1) 令宽高收敛至直径 2r 且叠加正弦挤压；v∈[1,2] 按二次贝塞尔求切线角并将椭圆拉长 (1+0.5·sin(πp))、压扁 (1-0.25·sin(πp))。

## 生命周期与快速触发

快速连续点击并发管理多枚飞行点互不阻断。

## 框架无关行为

输入：点击任意源标签或播放按钮，观察 150 ms 坍缩 + 300 ms 飞点弧线 + 半程交接点亮。

状态从 `{"source": "capsule"}` 到 `{"target": "rail-slot"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

状态变化即时可达，减动模式下直接跳过飞行激活目标。

## 性能（静态分析，无 FPS 或内存实测）

单层覆层 Canvas 仅绘单椭圆，开销极低。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/droiddeck/launcher/ui/SharedMotion.kt:124` — `FlightDot`](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/src/main/java/com/droiddeck/launcher/ui/SharedMotion.kt#L124)
