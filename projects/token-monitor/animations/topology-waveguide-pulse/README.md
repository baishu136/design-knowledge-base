# 仪表盘多设备拓扑波导光束与节点接力扫光（9915）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9915) · 独立 Web 演示录制，动图经过采样和停帧。

[![仪表盘多设备拓扑波导光束与节点接力扫光（9915）](../../../../previews/token-monitor/9915.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9915)

ID：`token-monitor.animation.topology-waveguide-pulse` · source-verified · 原项目未运行

在 Dashboard 三列设备→聚合中心→工具拓扑图中，偏态钟形多色波导脉冲沿三次贝塞尔连线以 2.9s 周期掠过，抵达端口瞬间与 CSS 端口放大（1.36×）和卡片边框扫光精准接力，随后在 75% 静默期内自动休眠零重绘。

适用：有向数据流图、多设备同步拓扑与 AI Agent 路由监控面板。

不适用：无方向力导向大图或需高频手势缩放平移的超大规模画布。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
