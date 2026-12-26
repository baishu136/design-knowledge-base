# Odometer Stepper 滚轮步进器（8104）

`ui-moments.component.odometer-stepper` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8104) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

0–99 机械里程表风格数字步进器，跨位方向一致且支持长按渐进加速与触边轻晃。

## 结构

高 54px 胶囊 .stepper 内排减号 .step、两列滚轮视窗 .reels[role="spinbutton"]（每列 .strip 含 11 格 0..9,0）及加号 .step。

## 参数

按钮 44×44px（按压 scale .86）；数字 26px/650 tabular-nums，行高 1.5em，上下 22%/78% 渐变遮罩，前导零透明度 .28；滚动 420ms；长按首延 420ms、间隔 140ms×0.86 下限 45ms；触边轻晃 300ms ±4px。

## 交互状态

常规、按钮按压连发（data-pressing）、边界软禁用（aria-disabled="true" 透明度 .38，仍允许点击触发触边轻晃）、聚焦态。

## 输入、输出与状态

role="spinbutton" 支持 Arrow(±1)/PageUp/PageDown(±10)/Home/End，同步更新 aria-valuenow 与按钮 aria-disabled。

## 反馈与生命周期

连发中断用 DOMMatrixReadOnly 读取在途 m42 像素无缝续接；第 11 格 0 完成瞬间静默归位第 1 格 0，9→0 与 0→9 绝不倒转。

## 框架无关迁移

扩展更多位数时动态生成 .reel 列；按钮故意采用 aria-disabled 保留触边反馈，表单接入时须在事件层拦截越界提交。

## 最小用法（说明性片段，未编译）

```
<div class="stepper"><button class="step" data-step="-1">−</button><div class="reels" role="spinbutton" tabindex="0" aria-valuemin="0" aria-valuemax="99" aria-valuenow="8">...</div><button class="step" data-step="1">+</button></div>
```

## 限制

浮点小数、货币大数或需直接自由键入任意数字的表单项。

## 源码

- [`gallery/originals/index.html:237` — `odometer-stepper CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L237)
- [`gallery/originals/index.html:429` — `odometer-stepper HTML`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L429)
- [`gallery/originals/index.html:747` — `odometer-stepper JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L747)
- [`gallery/originals/index.html:786` — `odometer roll WAAPI`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L786)
- [`gallery/originals/index.html:829` — `odometer accelerate`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L829)
