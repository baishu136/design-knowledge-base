# 实时 Token 速率波形卡片（9604）

`token-monitor.component.live-token-rate-card` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9604) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

通过主小组件页脚实时速率按钮（或 Edge Dock 统计格）呼出，集中展示实时输出速率（`tok/s`）与燃速（`TPM`）、最近 1–5 分钟平滑折线波形与分设备/分模型明细。

## 结构

触发端 `.live-token-rate`（`anchor-name: --footer-live-rate` + 闪电图标 + 读数）+ 锚定于正上方的 `.live-token-rate-card`（`position-area: top center`），内部含标题状态点、左侧可切模式主数字 `.live-rate-figure`、右侧 `42%` 宽 `52px` 高 SVG 波形 `.live-rate-chart` 与底部可滚动模型明细列表。

## 参数

卡片宽 `calc(280px + 2px)`（窄窗 `max-width: calc(100vw - 24px)`）、内边距 `12px 14px 10px`、锚距 `5px`、`:popover-open::before` 向下 6px 透明悬停桥接热区；主字号 `tok/s` 30px / `TPM` 24px；时间窗下限 `60_000ms`、SVG 坐标 `144×59`（渲染高 `52px`）、线宽 `1.5px`、路径插值 `500ms`、点脉冲 `480ms`、空闲淡退 `450ms`。

## 交互状态

noSample（`—`）、live（状态点 `--success` + 新采样触发点脉冲与 620ms 闪电柔光）、idle（按钮降透明度 0.52、图表 0.7、点 0.55）、speed vs burn 一键切换；页脚刷新或打开设置时经 CSS `:has()` 自动避让隐藏。

## 输入、输出与状态

`describe({ t, locale, compactUnits, sample, mode })` 输出纯视图模型；`render(card, { t, details, history, now, resolve, animate, opening })` 驱动渲染与 `WeakMap<SVGSVGElement, Plot>` 连续曲线状态。

## 反馈与生命周期

速率低于 0.1 显示 `<0.1` 避免误报零值；空闲立即撤消活跃点脉冲；通过 `:popover-open::before` 透明桥接消除鼠标从触发按钮移入卡片时的悬停中断。

## 框架无关迁移

纯函数 `describe`、单调保形 SVG 路径生成与 Anchor 悬停桥接完全独立于 Electron，可直接用于任意 AI 流式控制台或 APM 实时速率卡片。

## 最小用法（说明性片段，未编译）

```
const details = TokenMonitorLiveRateCard.describe({ t, locale: "zh-CN", sample, mode: "speed" });
TokenMonitorLiveRateCard.render(cardEl, { t, details, history, animate: !reducedMotion });
```

## 限制

依赖 CSS Anchor Positioning 与 Popover API；超过 20Hz 的超密采样需先降采样，否则 500ms 路径插值会持续重目标。

## 源码

- [`src/electron/renderer/liveRateCard.js:56` — `MIN_SPAN_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/liveRateCard.js#L56)
- [`src/electron/renderer/liveRateCard.js:57` — `TRANSITION_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/liveRateCard.js#L57)
- [`src/electron/renderer/styles.css:8005` — `.live-token-rate anchor`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L8005)
- [`src/electron/renderer/styles.css:8137` — `.live-token-rate-card`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L8137)
- [`src/electron/renderer/styles.css:8142` — `.live-token-rate-card position-area`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L8142)
- [`src/electron/renderer/styles.css:8206` — `.live-token-rate.is-fresh`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L8206)
