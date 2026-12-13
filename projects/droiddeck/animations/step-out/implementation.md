# 实现原理

根据宿主剩余空间选择左右侧，必要时向上绘制。路径由锚点与两条运动边构成，扩展宽度很小时限制凹角，避免反折。分析上，展开用弹性定位，关闭用定长曲线交还原位。可用单条 SVG 路径加分层列表移植，避免拼接两个独立圆角矩形。

## 生命周期与快速触发

LaunchedEffect 的键含 open、测量结果和位置。未长出就关闭可直接回调，进行中翻边先校正侧边。键盘模式退出尝试归还入口焦点。

## 框架无关行为

输入：open 改变，且已测得锚点与内容

状态从 `{"edge": "按钮侧边", "bottom": "按钮底部", "pieces": 0}` 到 `{"edge": "容纳目标宽度", "bottom": "按钮底部 + 6dp + 内容高度（向下时）", "pieces": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

项目关闭动画或系统比例为 0 时 Motion.tw/sp 使用 snap，显式延时由 Motion.ms 缩放。键盘模式会重试首项聚焦。

## 性能（静态分析，无 FPS 或内存实测）

Canvas 路径和描边逐帧更新，内容测量是额外成本。复用路径并限制每行独立动画对象数量，跟页面离开时直接整体淡出。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/droiddeck/launcher/ui/StepOut.kt:175` — `StepOutPanel`](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/src/main/java/com/droiddeck/launcher/ui/StepOut.kt#L175)
- [`app/src/main/java/com/droiddeck/launcher/ui/StepOut.kt:75` — `stepPath`](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/src/main/java/com/droiddeck/launcher/ui/StepOut.kt#L75)
- [`app/src/main/java/com/droiddeck/launcher/ui/StepOut.kt:141` — `stepItem`](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/src/main/java/com/droiddeck/launcher/ui/StepOut.kt#L141)
- [`app/src/main/java/com/droiddeck/launcher/ui/FrontEndScreen.kt:360` — `Motion.Ease`](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/src/main/java/com/droiddeck/launcher/ui/FrontEndScreen.kt#L360)
