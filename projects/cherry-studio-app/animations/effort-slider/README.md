# 离散滑杆磁吸（1611）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1611) · 独立 Web 演示录制，动图经过采样和停帧。

[![离散滑杆磁吸（1611）](../../../../previews/cherry-studio-app/1611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1611)

ID：`cherry-studio-app.animation.effort-slider` · source-verified · 原项目未运行

拖动跟手并靠近档位磁吸；释放200ms无回弹吸附。

适用：少量离散模型推理档位

不适用：连续精确数值输入或密集档位不应保留同一磁吸范围

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `e6d157d2ea60`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
