# 月付与年付次滑块切换（5611）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5611) · 独立 Web 演示录制，动图经过采样和停帧。

[![月付与年付次滑块切换（5611）](../../../../previews/smooth-option-switcher/5611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#5611)

ID：`smooth-option-switcher.animation.billing-glide` · source-verified · 无头 Chromium 156 的两份静态参考页，覆盖选中、插值、键盘与减弱动态。快速往返出现误命中，详见运行记录。

月付切到年付时浅色底块沿右半区横移，选中文字变黑，另一项转灰。主滑块保持不动。

适用：等宽单行二选一、记住上次选择的分段控件。

不适用：拖拽跟随、RTL 未重新定义方向的布局、动态不等宽标签。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。

[运行证据](../../references/browser-checks.md) · [独立示例](../primary-glide/examples/README.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `190a9fca0dca`。

[交互 HTML 演示](../primary-glide/examples/switcher.html) · [范围与验证](../primary-glide/examples/example.json)
