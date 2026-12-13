# 实现原理

令 q 为进度 p 经手势曲线的结果，s=1−0.15q。以中心缩放，左缘手势向右平移 W(1−s)/2−8dp×q，右缘取反。局部圆角取系统半径×q/s，抵消缩放。背页最大遮罩按背景亮度 <0.5 分档。分析上，先减小前景再移走可在松手前预告目的地，取消时无需重载背页。

## 生命周期与快速触发

新手势取消 ending Job 并 reset。提交后退出页停在不可见状态直到被移除，取消时受 NavDisplay 实际结束约束。

## 框架无关行为

输入：导航进入 InProgress 且当前页面是进入或退出目标。结束按 navigator.current 是否变化分流。

状态从 `{"scale": 1, "offset_y_dp": 0, "alpha": 1}` 到 `{"commit": "alpha=0，转场卸载", "cancel": "进度归零，清空事件"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：竖向取 r=min(2|dy|/H,1)，偏移为 sign(dy)×(1−(1−r)²)×max(0,H(1−s)/2−8dp)。上游使用系统进度和路由结果，无本地提交阈值。

## 无障碍

该装饰器未单列减动分支。建议保留系统返回与按钮替代，减动下直接换页。

## 性能（静态分析，无 FPS 或内存实测）

graphicsLayer 明确使用 Offscreen 将整页作为一张图合成，可能增加全屏纹理和双页内存。优先检查长列表与大图，取消后释放离场层。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt:109` — `predictiveBackPop`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt#L109)
- [`core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt:149` — `settle`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt#L149)
- [`core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt:233` — `applyClosingMotion`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt#L233)
- [`core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt:161` — `PredictiveBack`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt#L161)
- [`core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt:227` — `drawScrim`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt#L227)
