# 导航矢量变形与三圆点波浪（2620）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2620) · 独立 Web 演示录制，动图经过采样和停帧。

[![导航矢量变形与三圆点波浪（2620）](../../../../previews/mihon/2620.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2620)

ID：`mihon.animation.nav-avd-morph` · source-verified · 原项目未运行

聚合三枚经典矢量动画：两段圆头胶囊反向旋转 ±45° 的 300 ms 折叠箭头、67 ms 阶梯错峰蓄力跳动的三圆点以及 300/600 ms 双轨过冲旋转导航图标。

适用：底部导航栏激活态、折叠标题箭头与菜单溢出按钮。

不适用：需要写实插画或复杂位图过渡。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `2cf5477dd036`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
