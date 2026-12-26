# 贴边凹弧停靠轨与弹出详情卡（9601）

`token-monitor.component.edge-dock-rail-and-card` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9601) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

常驻屏幕左/右边缘的非激活监控停靠轨，默认缩为拉手或贴边常驻，悬停/点击提供商配额环或统计格时在内侧弹出带尖尾详情气泡卡，全程不抢夺当前 IDE/终端焦点。

## 结构

三窗口协同（peek 拉手窗 + rail 凹形停靠轨窗 + bubble 详情卡窗）。每窗由底层全窗 `<svg class="edge-dock-shape">`（同时输出同源贝塞尔指令给 macOS Vibrancy/Liquid Glass 遮罩或 Windows Direct2D HostBackdrop）与上层 `.edge-dock-content` 单元格/卡片内容组成。

## 参数

轨道宽 64px、凹肩 28px、圆角 20px、格高 70px（紧凑 54px）/统计格 56px（紧凑 48px）；拉手 10×88px（靠近 48px 唤醒放大至 8×80px）；气泡卡宽 280px + 12px 尖尾（圆角 18px）；指针意图延时：展开 140ms（落拉手 <=60ms）、隐藏宽限 320ms、气泡 70ms、双屏越界容错 24px；缩放 0.75–1.5（预设 0.85/1/1.25）且超工作区二分压缩；离边 >24px 经 160ms 变形为悬浮胶囊。

## 交互状态

hidden（拉手）、approach（靠近放大）、revealed（展开轨道）、focused-cell（环形发光 + 气泡卡）、dragging（拖边/浮空变形）、alwaysExceptFullScreen（全屏自动隐退）；单元格具 running（旋转内弧）、waiting（橙色脉动环优先于 running）、stale/error（35% 透明度）、low/critical 告警态。

## 输入、输出与状态

输入：cells、settings（mode/side/size/bubbleSize/allDisplays）、appearance、limitProbes；输出：onPlacementChange、onRefreshLimits、onToggleRateMode、onSwitchCodexAccount、performHaptic；纯状态机 `createEdgeDockIntent().tick(input, now)` 返回 reveal/retract/bubble 副作用。

## 反馈与生命周期

隐藏态通过 `.is-surface-hidden * { animation-play-state: paused !important; }` 冻结全部永久动画；macOS <=15 隐藏时停泊窗体到屏外规避空间切屏闪烁；Windows 详情卡弹簧移动期间保持全高并跳过交叉淡出防透明 HWND 卡顿。

## 框架无关迁移

复用 `edgeDock/geometry.js` + `shapes.js` 纯几何与指针走廊意图状态机（140ms 驻留 / 320ms 宽限 / `edgeDockCorridorBounds` 防斜移误关），在 Web 中以单层浮动容器 + SVG 路径替代三窗口宿主。

## 最小用法（说明性片段，未编译）

```
const intent = createEdgeDockIntent();
const effects = intent.tick({ inTrigger: true, inRail: false, inBubble: false }, Date.now());
const d = toSvgPath(railCommands({ width: 64, height: 320, side: "right", shoulder: 28, radius: 20 }));
```

## 限制

强依赖桌面级指针轮询与非激活置顶窗口，不适用于触屏移动设备、Linux 原生 Wayland（无全局坐标）或复杂模态输入表单。

## 源码

- [`src/electron/edgeDock/geometry.js:14` — `EDGE_DOCK_METRICS.railWidth`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/edgeDock/geometry.js#L14)
- [`src/electron/edgeDock/geometry.js:17` — `EDGE_DOCK_METRICS.shoulder`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/edgeDock/geometry.js#L17)
- [`src/electron/edgeDock/geometry.js:54` — `EDGE_DOCK_METRICS.bubbleWidth`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/edgeDock/geometry.js#L54)
- [`src/electron/edgeDock/geometry.js:70` — `EDGE_DOCK_TIMING.revealDelayMs`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/edgeDock/geometry.js#L70)
- [`src/electron/edgeDock/geometry.js:73` — `EDGE_DOCK_TIMING.hideDelayMs`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/edgeDock/geometry.js#L73)
- [`src/electron/renderer/edgeDock/shapes.js:31` — `railCommands`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/edgeDock/shapes.js#L31)
- [`src/electron/renderer/edgeDock/shapes.js:96` — `bubbleCommands`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/edgeDock/shapes.js#L96)
- [`src/electron/edgeDock/controller.js:54` — `RAIL_MORPH_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/edgeDock/controller.js#L54)
- [`src/electron/renderer/edgeDock/dock.css:200` — `.edge-dock-ring-fill`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/edgeDock/dock.css#L200)
