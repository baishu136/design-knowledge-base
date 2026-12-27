# 扩散式引导分页（7201）

`paper-onboarding.component.intro-pages` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7201) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

少量引导页、逐项介绍

## 结构

PaperOnboarding → 背景填充层、图文层、分页容器和手势层

## 参数

默认分页半径 8/22pt，间隔 20pt，页背景与字体由数据源注入。

## 交互状态

未选空心，选中放大并显示图标。前进时原选中点填色，后退时清空原点。点击受代理开关限制，未见独立悬停、焦点或按下皮肤。

## 输入、输出与状态

dataSource、delegate、currentIndex(_:animated:)。通过 onboardingWillTransitonToIndex、onboardingDidTransitonToIndex 和离开回调通知宿主。

## 反馈与生命周期

有效索引先通知即将切换并写状态，再发起三个并发轨道。事务完成后通知完成。手势没有与进度一一映射。

## 框架无关迁移

先记录目的点位置，再移动指示器。一次更新只分配一个代次，清理旧轨道，保证最后一次选择生效。

## 最小用法（说明性片段，未编译）

```
已有数据源 source 与代理 handler 时，给 PaperOnboarding(pageViewBottomConstant: 32) 实例设置 dataSource、delegate，再调用 view.currentIndex(1, animated: true)。需提供至少两页。
```

## 限制

要求跟手预览、频繁随机跳转或复杂滚动表单。

## 源码

- [`Source/PaperOnboarding.swift:94` — `PaperOnboarding.currentIndex`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboarding.swift#L94)
- [`Source/PaperOnboarding.swift:144` — `tapAction`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboarding.swift#L144)
- [`Source/PaperOnboardingDataSource.swift:55` — `onboardingPageItemColor`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboardingDataSource.swift#L55)
- [`Source/PaperOnboardingDataSource.swift:59` — `onboardinPageItemRadius`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboardingDataSource.swift#L59)
- [`Source/PaperOnboardingDataSource.swift:63` — `onboardingPageItemSelectedRadius`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboardingDataSource.swift#L63)
- [`Source/PageView/PageView.swift:16` — `PageView.duration`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L16)
- [`Source/PageView/PageView.swift:163` — `moveContainerTo`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L163)
- [`Source/PageView/PageView.swift:91` — `PageView.currentIndex`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L91)
- [`Source/PageView/PageContainerView/PageContainer.swift:40` — `currenteIndex`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageContainerView/PageContainer.swift#L40)
- [`Source/PageView/PageContainerView/PageContainer.swift:57` — `animationItem`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageContainerView/PageContainer.swift#L57)
- [`Source/PageView/Item/PageViewItem.swift:44` — `animationSelected`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/Item/PageViewItem.swift#L44)
- [`Source/PageView/Item/PageViewItem.swift:25` — `PageViewItem.init`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/Item/PageViewItem.swift#L25)
- [`Source/PageView/PageView.swift:66` — `PageView.alpha`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L66)
- [`Source/PaperOnboarding.swift:67` — `pageViewBottomConstant`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboarding.swift#L67)
- [`Source/OnboardingContentView/OnboardingContentView.swift:20` — `Constants`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/OnboardingContentView.swift#L20)
- [`Source/OnboardingContentView/Item/OnboardingContantViewItem.swift:178` — `informationImageWidthConstraint`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/Item/OnboardingContantViewItem.swift#L178)
- [`Source/OnboardingContentView/Item/OnboardingContantViewItem.swift:85` — `titleCenterConstraint`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/Item/OnboardingContantViewItem.swift#L85)
- [`PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift:127` — `titleFont`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift#L127)
- [`PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift:128` — `descriptionFont`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift#L128)
- [`PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift:20` — `demo.page1`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift#L20)
- [`PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift:27` — `demo.page2`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift#L27)
- [`PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift:34` — `demo.page3`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift#L34)
- [`Source/GestureControl/GestureControl.swift:28` — `swipeLeft`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/GestureControl/GestureControl.swift#L28)
- [`Source/PaperOnboardingDelegate.swift:57` — `enableTapsOnPageControl`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboardingDelegate.swift#L57)
- [`Source/PageView/PageView.swift:81` — `PageView.height`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L81)
- [`paper-onboarding.podspec:11` — `deployment_target`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/paper-onboarding.podspec#L11)
- [`Source/FillAnimationView/FillAnimationView.swift:39` — `fillAnimation`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/FillAnimationView/FillAnimationView.swift#L39)
- [`Source/OnboardingContentView/OnboardingContentView.swift:132` — `showItemView`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/OnboardingContentView/OnboardingContentView.swift#L132)
