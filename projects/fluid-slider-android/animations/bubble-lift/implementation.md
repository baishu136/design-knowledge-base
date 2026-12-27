# 实现原理

每次读取实际 top 创建 ValueAnimator。数值圆片保持相对外圆的固定纵向内距。上升显式超调，回落使用平台默认。分析：短暂越过终点能区分按下与松开。浏览器按 Android 14 参考曲线计算，见项目交互说明。

## 生命周期与快速触发

两个函数只持有局部动画对象。快速松手时旧更新回调可能继续写同一矩形。示例只保留一条活动时间轴，重触发从当前值重新定向。

## 框架无关行为

输入：底条内 ACTION_DOWN，随后 ACTION_UP 或 ACTION_CANCEL

状态从 `{"top": "1.5H"}` 到 `{"held": "0.4H", "released": "1.5H"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：水平拖动不重置垂直时钟。松开时不等待抬升结束。

## 无障碍

未发现控件级减少动态分支。示例遵循 prefers-reduced-motion，保留即时读数并增加滑块语义和键盘操作。

## 性能（静态分析，无 FPS 或内存实测）

UI 线程逐帧更新矩形并请求重绘。没有逐帧 requestLayout。高频点击应跟踪并取消前一动画，控件卸载时清理。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:56` — `FluidSlider.duration`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L56)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:416` — `FluidSlider.onTouchEvent`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L416)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:584` — `FluidSlider.showLabel`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L584)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:600` — `FluidSlider.hideLabel`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L600)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:62` — `FluidSlider.geometry`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L62)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:320` — `FluidSlider.init`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L320)
