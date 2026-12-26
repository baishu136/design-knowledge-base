# Notch Slider 档位滑块（8105）

`ui-moments.component.notch-slider` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8105) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

基于原生 <input type="range"> 渐进增强的 5 档离散滑块（XS–XL），保留完整原生表单与读屏能力。

## 结构

210px .notch（变量 --v 驱动）叠放顶部 .notch-labels、透明覆盖轨道的原生 <input type="range" min="0" max="4"> 与纯视觉 .notch-track（含填充条、5 刻度点、弹性滑块）。

## 参数

轨道高 34px（圆角 17px）；刻度点 4×4px；滑块默认 34×28px，拖动 [data-drag] 展宽至 44px（margin-left -5px, scale .96）；位置/填充过渡 .45s var(--spring)；当前标签上浮 -3px。

## 交互状态

常规、拖动展宽（bindDrag native:true 仅标记状态不劫持原生输入）、原生 :focus-visible 经兄弟选择器绘制 2px 外框。

## 输入、输出与状态

完全复用原生 range 的 value/min/max/step 与 input/change 事件；脚本仅同步 --v、data-on 与可读 aria-valuetext。

## 反馈与生命周期

原生 range 承担值吸附与键盘步进，零后台物理循环；bindDrag(native:true) 补齐异常失焦后的拖动状态回收。

## 框架无关迁移

N 档扩展将公式分母 4 替换为 N-1；left/width 过渡含局部重排，不宜同屏同时动画数十个实例。

## 最小用法（说明性片段，未编译）

```
<div class="notch" style="--v:2"><div class="notch-labels">...</div><input type="range" min="0" max="4" step="1" value="2"><div class="notch-track">...</div></div>
```

## 限制

超过 7 档的密集标签（文字易撞车）或连续无级精细调节。

## 源码

- [`gallery/originals/inputs.html:150` — `notch-slider CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/inputs.html#L150)
- [`gallery/originals/inputs.html:282` — `notch-slider HTML`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/inputs.html#L282)
- [`gallery/originals/inputs.html:379` — `notch-slider JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/inputs.html#L379)
- [`gallery/originals/inputs.html:391` — `bindDrag native mode`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/inputs.html#L391)
