# 实现原理

下方辅助圆半径 12.5H，上圆半径 0.5H。按抬升量除以 1.1H 并截断得到进度，底部扩散系数由 0.25 收到 0.1。相交时从余弦定理求夹角，分离时交角取零。按两圆切向生成控制柄，柄长受连接距离限制。补偿底端到条顶的间距后填充。分析：只靠模糊难以维持同样的清晰边缘。

## 生命周期与快速触发

几何没有独立生命周期，下一帧直接取最新矩形。边界跳过时仍绘制读数。

## 框架无关行为

输入：气泡高度或 position 变化使 onDraw 重绘

状态从 `{"lift": 0, "bridge": "隐藏"}` 到 `{"lift": "1.1H", "bridge": "连接到条顶"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：按下热区之外先跳到绝对位置，后续按 Δx/(W−H) 累加并夹到 [0,1]，不引入惯性。

## 无障碍

未发现控件级减少动态分支。示例遵循 prefers-reduced-motion，保留即时读数并增加滑块语义和键盘操作。

## 性能（静态分析，无 FPS 或内存实测）

Canvas 重用 Path 和 Paint。向量转 Pair、List 和三角运算在热路径，建议把对称点改为标量并缓存只与高度有关的几何。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:473` — `FluidSlider.drawMetaball`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L473)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:57` — `FluidSlider.spread`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L57)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:389` — `FluidSlider.onDraw`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L389)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:320` — `FluidSlider.init`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L320)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:62` — `FluidSlider.geometry`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L62)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:416` — `FluidSlider.onTouchEvent`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L416)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:436` — `FluidSlider.relativeDrag`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L436)
