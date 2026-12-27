# overview

滑动是离散方向事件。点击要求 delegate.enableTapsOnPageControl 为 true，默认实现返回 true。tapAction 在调用 currentIndex 之后再次调用 will 回调，业务计数需防重复。超过末页进入离开回调，负索引不切页。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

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
