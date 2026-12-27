# 趋势进位与低位整圈滚动（2701）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2701) · 独立 Web 演示录制，动图经过采样和停帧。

[![趋势进位与低位整圈滚动（2701）](../../../../previews/number-flow/2701.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2701)

ID：`number-flow.animation.digit-carry` · source-verified · 原项目未运行

个位从 9 到 0 可只前进一格。启用连续插件时，变化位以下未变的数字也能转一圈。

适用：计数器、区间变化

不适用：把整圈误解为真实逐整数遍历

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `41c1be83b218`。

[交互 HTML 演示](../../components/number-display/examples/demo.html) · [范围与验证](../../components/number-display/examples/example.json)
