# 主滑块平移与 Free 文字变色（5612）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5612) · 独立 Web 演示录制，动图经过采样和停帧。

[![主滑块平移与 Free 文字变色（5612）](../../../../previews/smooth-option-switcher/5612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#5612)

ID：`smooth-option-switcher.animation.primary-glide` · source-verified · 无头 Chromium 156 的两份静态参考页，覆盖选中、插值、键盘与减弱动态。快速往返出现误命中，详见运行记录。

选中 Premium 时，主滑块向右移动自身宽度，Free 文字先变灰。返回时反向移动。

适用：等分的少量互斥选项，轨道宽度在切换中稳定。

不适用：不等宽、多行及需要真实页面导航语义的场景。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。

[运行证据](../../references/browser-checks.md) · [独立示例](../primary-glide/examples/README.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `190a9fca0dca`。

[交互 HTML 演示](examples/switcher.html) · [范围与验证](examples/example.json)
