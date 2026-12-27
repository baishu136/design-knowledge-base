# 液滴数值滑条（6201）

`fluid-slider-android.component.fluid-slider` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6201) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

范围明确、需要拖动时读数的连续选择

## 结构

FluidSlider → 底条与端点 → 路径及同色外圆 → 内圆与数字

## 参数

H 默认 56dp，可选 40dp。有效范围 0 至 1，默认 0.5。内圆直径比条高少 10dp。

## 交互状态

默认嵌入，按下抬升，移动更新读数，释放或取消回落。未见独立悬停、禁用、焦点和选中绘制分支。示例额外支持方向键。

## 输入、输出与状态

position、duration、bubbleText、startText、endText 和颜色。beginTrackingListener、positionListener、endTrackingListener。

## 反馈与生命周期

使用相对位移避免抓住滑块边缘后跳值。上下运动改变纵坐标，水平输入同时改变四个矩形的中心横坐标。

## 框架无关迁移

把位置和抬升量分开保存。重新按下时取消旧时钟，从当前高度开始。区分结束跟踪和确认操作。

## 最小用法（说明性片段，未编译）

```
在已有 Android Context 中创建 val slider = FluidSlider(context, FluidSlider.Size.NORMAL)，设置 slider.position = 0.35f，并由宿主加入布局。
```

## 限制

精确财务输入、不可撤销提交、无上方空间或宽度不超过条高的容器。

## 源码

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
