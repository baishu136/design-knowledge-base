# 实现原理

positionItemIndex 在轨道移动前调用 imageView.convert(imageView.center, to: onView)。以该点为圆心，CABasicAnimation 插值 path。分析：用长边 1.5 倍覆盖视图内部任意点到远角的理论上限，视图外的点不适用。

## 生命周期与快速触发

animationDidStop 没有检查 finished 标志。连续触发会创建并行临时层。示例用代次阻止旧完成回调覆写最终底色。

## 框架无关行为

输入：有效索引且能换算目标图标坐标

状态从 `{"radius_pt": 1}` 到 `{"radius": "max(W,H) × 1.5", "layer": "移除临时圆"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：识别方向后一次性推进，点击取目标索引。

## 无障碍

未见完整的系统减少动态分支。animated:false 仍会走背景动画，内容和点的部分实现忽略此标志。示例禁用全部过渡，并补充键盘与读数。

## 性能（静态分析，无 FPS 或内存实测）

路径插值与大面积覆盖可能增加离屏渲染，shouldRasterize 需测缓存失效率。结束后立即清除临时层。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Source/PaperOnboarding.swift:94` — `PaperOnboarding.currentIndex`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PaperOnboarding.swift#L94)
- [`Source/PageView/PageView.swift:96` — `positionItemIndex`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/PageView/PageView.swift#L96)
- [`Source/FillAnimationView/FillAnimationView.swift:39` — `fillAnimation`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/FillAnimationView/FillAnimationView.swift#L39)
- [`Source/FillAnimationView/FillAnimationView.swift:54` — `createCircleLayer`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/FillAnimationView/FillAnimationView.swift#L54)
- [`Source/FillAnimationView/FillAnimationView.swift:71` — `animationToRadius`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/FillAnimationView/FillAnimationView.swift#L71)
- [`Source/FillAnimationView/FillAnimationView.swift:86` — `animationDidStop`](https://github.com/Ramotion/paper-onboarding/blob/6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca/Source/FillAnimationView/FillAnimationView.swift#L86)
