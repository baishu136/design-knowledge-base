# overview

按下需落在底条内。触点在滑块方形热区以外时先跳转，再通知开始跟踪。拖动按增量更新。UP 和 CANCEL 均结束跟踪、回收标签、调用 performClick 并允许父容器恢复拦截。

## 浏览器曲线参考（adapted）

示例以 Android 14 标签为参照。令 t 为单程归一化进度、u=t−1。上升采用 1+u²(3u+2)，回落采用 (1−cos(πt))/2。前者张力 2 和后者默认插值器来自平台实现，未实测所有 Android 版本。见 [OvershootInterpolator](https://github.com/aosp-mirror/platform_frameworks_base/blob/android-14.0.0_r1/core/java/android/view/animation/OvershootInterpolator.java)、[ValueAnimator](https://github.com/aosp-mirror/platform_frameworks_base/blob/android-14.0.0_r1/core/java/android/animation/ValueAnimator.java) 和 [AccelerateDecelerateInterpolator](https://github.com/aosp-mirror/platform_frameworks_base/blob/android-14.0.0_r1/core/java/android/view/animation/AccelerateDecelerateInterpolator.java)。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:31` — `FluidSlider.Size`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L31)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:69` — `FluidSlider.defaults`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L69)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:56` — `FluidSlider.duration`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L56)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:320` — `FluidSlider.init`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L320)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:374` — `FluidSlider.onSizeChanged`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L374)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:177` — `FluidSlider.position`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L177)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:389` — `FluidSlider.onDraw`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L389)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:416` — `FluidSlider.onTouchEvent`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L416)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:473` — `FluidSlider.drawMetaball`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L473)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:584` — `FluidSlider.showLabel`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L584)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:600` — `FluidSlider.hideLabel`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L600)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:62` — `FluidSlider.geometry`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L62)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:57` — `FluidSlider.spread`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L57)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:64` — `FluidSlider.text`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L64)
- [`fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt:302` — `FluidSlider.density`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt#L302)
- [`fluid-slider/src/main/res/values/attrs.xml:3` — `FluidSlider`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/src/main/res/values/attrs.xml#L3)
- [`fluid-slider/build.gradle:12` — `minSdkVersion`](https://github.com/Ramotion/fluid-slider-android/blob/20ff3c9bc3e78ded1628053b6f1781ebca4e598d/fluid-slider/build.gradle#L12)
