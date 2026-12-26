# 实时 Token 速率单调保形 SVG 路径插值与脉冲点（9916）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9916) · 独立 Web 演示录制，动图经过采样和停帧。

[![实时 Token 速率单调保形 SVG 路径插值与脉冲点（9916）](../../../../previews/token-monitor/9916.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9916)

ID：`token-monitor.animation.live-rate-sparkline-morph` · source-verified · 原项目未运行

新实时速率采样到达时，折线与填充面积按单调保形三次贝塞尔在 500ms 内平滑左移推演，过期前缀点在到期时刻折叠收束，终点圆点同步升降并伴随 480ms 放大脉冲（2.3→3.55px），页脚闪电图标同步 620ms 轻弹发光。

适用：紧凑尺寸实时 Sparkline、吞吐率/CPU/延迟波形卡片。

不适用：包含数百采样点的大面积多序列折线图。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](../../components/live-token-rate-card/examples/demo.html) · [范围与验证](../../components/live-token-rate-card/examples/example.json)
