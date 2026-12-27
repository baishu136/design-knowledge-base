# overview

XML 属性或 Kotlin 构造器 → 尺寸与 Paint → RectF 缓存 → onTouchEvent → position 和 ValueAnimator → invalidate → onDraw。监听器宜只分派轻量状态变化。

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
