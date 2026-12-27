# 实现原理

入场先把说明底约束设为 110、标题间距减半并布局，再动画到 0 与原间距。退场把说明底约束减 110、标题间距乘 1.3 并淡出。110pt 是约束量，不能直接当作整组的屏幕位移。分析：减少两段正文同时可见的时间。

## 生命周期与快速触发

每次新建 item，旧项在完成回调移除。快速翻页需关注多代内容重叠。独立示例只保留当前项与最近一条退场项。

## 框架无关行为

输入：创建目标内容项

状态从 `{"in_alpha": 0, "out_alpha": 1}` 到 `{"in_alpha": 1, "out_removed": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未见完整的系统减少动态分支。animated:false 仍会走背景动画，内容和点的部分实现忽略此标志。示例禁用全部过渡，并补充键盘与读数。

## 性能（静态分析，无 FPS 或内存实测）

每次构造新视图并 layoutIfNeeded，图片解码和布局可能抢占主线程。提前准备相邻页，动态字号变化后重新量尺寸。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Source/PaperOnboarding.swift:94` — `PaperOnboarding.currentIndex`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboarding.swift#L94)
- [`Source/OnboardingContentView/OnboardingContentView.swift:44` — `currentItem`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/OnboardingContentView.swift#L44)
- [`Source/OnboardingContentView/OnboardingContentView.swift:20` — `Constants`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/OnboardingContentView.swift#L20)
- [`Source/OnboardingContentView/OnboardingContentView.swift:132` — `showItemView`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/OnboardingContentView.swift#L132)
- [`Source/OnboardingContentView/OnboardingContentView.swift:113` — `hideItemView`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/OnboardingContentView.swift#L113)
- [`Source/OnboardingContentView/Item/OnboardingContantViewItem.swift:85` — `titleCenterConstraint`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/Item/OnboardingContantViewItem.swift#L85)
- [`Source/OnboardingContentView/Item/OnboardingContantViewItem.swift:178` — `informationImageWidthConstraint`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/Item/OnboardingContantViewItem.swift#L178)
