# 双边预测返回与取消回落（2617）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2617) · 独立 Web 演示录制，动图经过采样和停帧。

[![双边预测返回与取消回落（2617）](../../../../previews/mihon/2617.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2617)

ID：`mihon.animation.predictive-back` · source-verified · 原项目未运行

离场页缩到手势对侧，随手指上下跟随。取消回满屏，提交则下落淡出并揭开背页。

适用：有真实返回栈、可提前绘制上一页的阅读界面。

不适用：根页面、上页含敏感内容或双页合成代价过高。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `2cf5477dd036`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
