# 实现原理

变化圆的直径约束从 16 到 44pt，描边路径半径减去线宽的一半。图标 alpha、圆形路径、填色并行。按 n 页、选中半径 R、间隔 g 和索引 i，容器中心偏移为 ((n+1)R+(n−1)g)/2 − R − (R+g)i。分析：先完成选中反馈，再让运动停稳。

## 生命周期与快速触发

索引不变会跳过点切换。前进时仅旧点填色，后退清空旧点，跳页不保证所有之前的点都已填充。路径用 forwards 且未自动移除。

## 框架无关行为

输入：有效索引变化

状态从 `{"radius_pt": 8, "icon_alpha": 0}` 到 `{"radius_pt": 22, "icon_alpha": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未见完整的系统减少动态分支。animated:false 仍会走背景动画，内容和点的部分实现忽略此标志。示例禁用全部过渡，并补充键盘与读数。

## 性能（静态分析，无 FPS 或内存实测）

直径与中心约束触发布局，审查快速往返时形状层动画累积。大量页宜改为可见窗口。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Source/PageView/PageView.swift:16` — `PageView.duration`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L16)
- [`Source/PageView/PageView.swift:91` — `PageView.currentIndex`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L91)
- [`Source/PageView/PageView.swift:163` — `moveContainerTo`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L163)
- [`Source/PageView/PageContainerView/PageContainer.swift:40` — `currenteIndex`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageContainerView/PageContainer.swift#L40)
- [`Source/PageView/PageContainerView/PageContainer.swift:57` — `animationItem`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageContainerView/PageContainer.swift#L57)
- [`Source/PageView/Item/PageViewItem.swift:44` — `animationSelected`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/Item/PageViewItem.swift#L44)
- [`Source/PageView/Item/PageViewItem.swift:139` — `circleBackgroundAnimation`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/Item/PageViewItem.swift#L139)
- [`Source/PageView/Item/PageViewItem.swift:25` — `PageViewItem.init`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/Item/PageViewItem.swift#L25)
- [`Source/PaperOnboardingDataSource.swift:59` — `onboardinPageItemRadius`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboardingDataSource.swift#L59)
- [`Source/PaperOnboardingDataSource.swift:63` — `onboardingPageItemSelectedRadius`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboardingDataSource.swift#L63)
- [`Source/PageView/PageView.swift:66` — `PageView.alpha`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L66)
