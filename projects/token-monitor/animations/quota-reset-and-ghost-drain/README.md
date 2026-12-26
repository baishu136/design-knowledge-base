# 配额同步回满与幽灵残影衰减（9921）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9921) · 独立 Web 演示录制，动图经过采样和停帧。

[![配额同步回满与幽灵残影衰减（9921）](../../../../previews/token-monitor/9921.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9921)

ID：`token-monitor.animation.quota-reset-and-ghost-drain` · source-verified · 原项目未运行

扣减配额时留下一条缓慢追赶的幽灵残影条直观表达消耗量；周期重置时多行同步按动态时长（900 + 7×Δ）平滑回满并在到达前 252 ms 点亮完成辉光。

适用：API 配额表、体力条、信用额度与任务缓冲指示器。

不适用：对瞬时误差零容忍且禁止缓动的硬件报警条。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
