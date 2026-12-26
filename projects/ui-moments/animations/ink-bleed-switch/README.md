# 墨滴开关扩散与滑块挤压（8611）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8611) · 独立 Web 演示录制，动图经过采样和停帧。

[![墨滴开关扩散与滑块挤压（8611）](../../../../previews/ui-moments/8611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8611)

ID：`ui-moments.animation.ink-bleed-switch` · source-verified · 原项目未运行

开启时滑块横向压扁再纵拉回弹滑向右侧，轨道墨色从左圆心呈圆形 clip-path 铺满并溅出 3 粒墨珠，滑块墨芯缩隐；关闭反向收回。

适用：独立设置开关、模式主开关。

不适用：高密度批量表格或极窄微型开关。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](../../components/ink-switch/examples/demo.html) · [范围与验证](../../components/ink-switch/examples/example.json)
