# 实现原理

q=clamp(−p,−1,1)，绕 Y 旋转 67.5°·sin(qπ/2)，再沿局部 Z 退 0.5S|q|。zIndex=100−Int(|q|)。分析推断，正弦使外侧角度变化趋缓，中心附近更敏感。CSS 必须把局部深度放在旋转右侧。 变换随布局位置同步重算。以下关键帧描述向前翻页的一张入场卡，p 从 1 减到 0，退出卡同时取 p−1。反向滚动直接倒读。

## 生命周期与快速触发

拖动反向时由新 p 直接求值，无单独的动画队列。复用时清除上一样式的矩阵和层级，避免切换残留。系统减速中断细节未实测。

## 框架无关行为

输入：横向滚动或程序翻页改变可见项位置 p=(卡片中心−视口中心)/S，S 为主轴尺寸加建议间距。

状态从 `{"p": 1, "y_deg": -67.5, "z_S": -0.5}` 到 `{"p": 0, "y_deg": 0, "z_S": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：布局负责吸附，变换器不处理速度。示例的固定时长按钮补间和释放舍入为 Web 改编。

## 无障碍

未见该分支显式判断减少动态。建议保留页码和键盘翻页，关闭自动播放并直接显示目标页。

## 性能（静态分析，无 FPS 或内存实测）

滚动触发布局失效和可见属性更新。检查透视阴影的重绘与邻卡遮挡，限制同时保留的全尺寸纹理。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Sources/FSPageViewTransformer.swift:162` — `coverFlow`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L162)
- [`Sources/FSPageViewLayout.swift:285` — `applyTransform`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L285)
- [`Sources/FSPageViewTransformer.swift:238` — `proposedInteritemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L238)
- [`Sources/FSPageViewLayout.swift:160` — `targetContentOffset`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L160)
- [`FSPageViewExample-Swift/FSPagerViewExample/TransformerExampleViewController.swift:29` — `transformer sizes`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/FSPageViewExample-Swift/FSPagerViewExample/TransformerExampleViewController.swift#L29)
- [`Sources/FSPageViewTransformer.swift:171` — `coverFlow projection`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L171)
