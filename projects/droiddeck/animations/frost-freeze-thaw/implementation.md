# 实现原理

为卡片尺寸预生成分形针状晶体与三角碎片表；冻结期按晶体延迟逐笔绘制生长，解冻期为碎片赋予外爆初速度、重力加速度与旋转角速度。背景使用本地实景插画。

## 生命周期与快速触发

冰封或崩落途中反向点击直接重算下一阶段，无资源泄漏。

## 框架无关行为

输入：点击冻结/解冻按钮随时打断并切换冰晶凝结与碎冰崩落。

状态从 `{"frost": 0, "scale": 1.0}` 到 `{"frost": 1, "scale": 0.82}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

提供明确语义按钮状态与文字提示；减动模式下仅切换静态冷色调与文字徽章。

## 性能（静态分析，无 FPS 或内存实测）

预生成晶体表避免每帧分配对象，单 Canvas 高效绘制。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/droiddeck/launcher/ui/SessionFrost.kt:78` — `CRYSTALS`](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/src/main/java/com/droiddeck/launcher/ui/SessionFrost.kt#L78)
