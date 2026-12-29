# 实现原理

仅 |p|≤1 显示，s=max(0.85,1−|p|)。α=0.6+0.4(s−0.85)/0.15。令 A=S(1−s)/2，B=跨轴长度(1−s)/2，主轴附加位移 sign(p)(2B−A)。缩放和透明度同步封顶，跨轴补偿随宽高比变化。 变换随布局位置同步重算。以下关键帧描述向前翻页的一张入场卡，p 从 1 减到 0，退出卡同时取 p−1。反向滚动直接倒读。

## 生命周期与快速触发

拖动反向时由新 p 直接求值，无单独的动画队列。复用时清除上一样式的矩阵和层级，避免切换残留。系统减速中断细节未实测。

## 框架无关行为

输入：横向或纵向滚动或程序翻页改变可见项位置 p=(卡片中心−视口中心)/S，S 为主轴尺寸加建议间距。

状态从 `{"p": 1, "scale": 0.85, "alpha": 0.6}` 到 `{"p": 0, "scale": 1, "alpha": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：布局负责吸附，变换器不处理速度。示例的固定时长按钮补间和释放舍入为 Web 改编。

## 无障碍

未见该分支显式判断减少动态。建议保留页码和键盘翻页，关闭自动播放并直接显示目标页。

## 性能（静态分析，无 FPS 或内存实测）

滚动触发布局失效和可见属性更新。旋转屏幕后重算边距，避免缓存旧尺寸造成跳变。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Sources/FSPageViewTransformer.swift:36` — `zoomOut`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L36)
- [`Sources/FSPageViewLayout.swift:285` — `applyTransform`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L285)
- [`Sources/FSPageViewTransformer.swift:238` — `proposedInteritemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L238)
- [`Sources/FSPageViewLayout.swift:160` — `targetContentOffset`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L160)
- [`FSPageViewExample-Swift/FSPagerViewExample/TransformerExampleViewController.swift:29` — `transformer sizes`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/FSPageViewExample-Swift/FSPagerViewExample/TransformerExampleViewController.swift#L29)
- [`Sources/FSPageViewTransformer.swift:37` — `zoomOut floor`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L37)
- [`Sources/FSPageViewTransformer.swift:30` — `minimumAlpha`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L30)
