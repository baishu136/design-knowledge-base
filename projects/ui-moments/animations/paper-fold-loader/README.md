# 纸张折叠 3D 透视折页加载器（8618）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8618) · 独立 Web 演示录制，动图经过采样和停帧。

[![纸张折叠 3D 透视折页加载器（8618）](../../../../previews/ui-moments/8618.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8618)

ID：`ui-moments.animation.paper-fold-loader` · source-verified · 原项目未运行

三张由 color-mix 区分浓淡的纸页在 3D 透视内以负相位延迟依次沿左下折痕掀起、微幅回摆后归位，2.4s 无限循环。

适用：不确定时长等待占位与轻量详情打开加载指示（站内复用为 18px/1.45s 徽标）。

不适用：需精确百分比的确定进度或低端环境大面积平铺。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
