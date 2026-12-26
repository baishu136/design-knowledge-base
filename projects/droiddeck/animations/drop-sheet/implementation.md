# 实现原理

将面板位移 pull、内部内容错峰 pieces(12) 与触发按钮弹跳 ride 拆为独立弹簧变量，使开合瞬间具有鲜明的重量与缓冲层次。

## 生命周期与快速触发

开合途中反向点击或拖拽即时中断接管。

## 框架无关行为

输入：点击拉下/收起按钮或直接上下拖拽手柄测试过门槛吸附。

状态从 `{"open": false, "progress": 0}` 到 `{"open": true, "progress": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

收起时内容区 inert 防误聚焦，Esc 快捷收起。

## 性能（静态分析，无 FPS 或内存实测）

纯 transform/opacity 驱动，无反复测量高度。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/droiddeck/launcher/ui/DropSheet.kt:94` — `DROP_PIECES`](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/src/main/java/com/droiddeck/launcher/ui/DropSheet.kt#L94)
