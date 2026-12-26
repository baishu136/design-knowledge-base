# 高密度明细行 FLIP 重排、错峰入场与条形缩放（9914）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9914) · 独立 Web 演示录制，动图经过采样和停帧。

[![高密度明细行 FLIP 重排、错峰入场与条形缩放（9914）](../../../../previews/token-monitor/9914.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9914)

ID：`token-monitor.animation.breakdown-flip-reorder` · source-verified · 原项目未运行

用量排名或周期切换刷新列表时，保留行沿 Y 轴以 280ms FLIP 滑入新名次，新增行以 7px 上浮 + 18ms 错峰（上限 6 项）在 240ms 内淡入，占比条纯 GPU `scaleX` 与数字 420ms 同步推进；超 40 行自动熔断保护帧率。

适用：实时排行榜、多模型/多设备用量占比列表与动态权重分布。

不适用：超过 40 行同时剧烈重排的巨型表格（应直接走列表虚拟化或本模块内置降级路径）。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
