# 分位数字读数（2201）

`number-flow.component.number-display` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2201) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

金额、余额、累计量

## 结构

前缀 → 整数与小数 → 后缀，单独保留分隔符

## 参数

默认十进制，900ms 位移与 450ms 透明度。字体颜色跟随宿主。

## 交互状态

首次建立静态值，后续按趋势滚动；动画可禁用。作为只读输出无悬停、按压、选中或焦点行为。

## 输入、输出与状态

value、format、locales、trend、digits、plugins、animated。以最终字符串作为可访问输出。

## 反馈与生命周期

数字位置按位权复用。新增或消失的位另做透明度过渡。

## 框架无关迁移

以个位和小数点为锚，符号独立处理。示例限定非负整数。

## 最小用法（说明性片段，未编译）

```
注册组件后给 number-flow 元素的 value 依次赋 999 和 1000。
```

## 限制

逐帧更新的原始遥测数据，或需要复制完整精度的编辑器。

## 源码

- [`packages/number-flow/src/index.ts:34` — `NumberFlow`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/index.ts#L34)
- [`packages/number-flow/src/lite.ts:70` — `NumberFlowLite.defaultProps`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L70)
- [`packages/number-flow/src/lite.ts:186` — `computedAnimated`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L186)
- [`packages/number-flow/src/lite.ts:634` — `Digit`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L634)
- [`packages/number-flow/src/lite.ts:731` — `Digit.getDelta`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L731)
- [`packages/number-flow/src/lite.ts:335` — `Num.didUpdate`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L335)
- [`packages/number-flow/src/lite.ts:550` — `AnimatePresence`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L550)
- [`packages/number-flow/src/plugins/continuous.ts:31` — `getDelta`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/plugins/continuous.ts#L31)
- [`packages/number-flow/src/styles.ts:72` — `halfMaskHeight`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/styles.ts#L72)
- [`packages/number-flow/src/styles.ts:100` — `--scale-x`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/styles.ts#L100)
