# 持续旋转的确定进度（2613）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2613) · 独立 Web 演示录制，动图经过采样和停帧。

[![持续旋转的确定进度（2613）](../../../../previews/mihon/2613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2613)

ID：`mihon.animation.combined-progress` · source-verified · 原项目未运行

未知进度与确定进度交叉淡入；确定进度圆环也持续旋转。

适用：下载/解析中仍有工作进行的状态

不适用：必须将0%和未知进度区分的业务，需独立mode输入

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `4823ba69ca65`。

[交互 HTML 演示](../../components/combined-progress/examples/demo.html) · [范围与验证](../../components/combined-progress/examples/example.json)
