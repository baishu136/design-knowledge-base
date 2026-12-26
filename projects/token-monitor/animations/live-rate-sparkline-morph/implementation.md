# 实现原理

通过对齐 SVG 路径指令数，使浏览器原生 WAAPI 能直接平滑插值 `d: path(...)`；`path_morph` 未向 WAAPI 显式传入 `easing`，依规范保持 `null` 不凭空改写。

## 生命周期与快速触发

新采样在 500ms 过渡中途到达时，`displayedVertices()` 按 `line.currentTime` 线性插值重构当前肉眼可见曲线作为新起点，并递减过期点剩余寿命，彻底消除回弹跳帧。

## 框架无关行为

输入：同源同模式（`speed`/`burn`）下新时间戳采样到达实时速率卡片，或页脚按钮加 `.is-fresh`。

状态从 `{"vertices": "live interpolated current curve + expiring prefix points", "dot_radius_px": 2.3, "footer_flash_scale": 0.86}` 到 `{"vertices": "re-mapped monotone cubic Bezier path", "dot_peak_radius_px": 3.55, "footer_flash_peak_scale": 1.13}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

减动开启时传 `animate = false` 直接 `setAttribute("d", ...)` 并标 `data-rate-motion="off"`；SVG 含 `<desc>` 读屏描述。

## 性能（静态分析，无 FPS 或内存实测）

WAAPI 省去每帧脚本拼串，但 SVG `d` 属性插值仍触发矢量重绘；因画布仅 `144×52px` 面积极小推测开销轻微，需实机核查。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/liveRateCard.js:56` — `MIN_SPAN_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/liveRateCard.js#L56)
- [`src/electron/renderer/liveRateCard.js:57` — `TRANSITION_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/liveRateCard.js#L57)
- [`src/electron/renderer/liveRateCard.js:138` — `dot pulse peak`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/liveRateCard.js#L138)
- [`src/electron/renderer/liveRateCard.js:140` — `dot pulse timing`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/liveRateCard.js#L140)
- [`src/electron/renderer/liveRateCard.js:184` — `bezier inset`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/liveRateCard.js#L184)
- [`src/electron/renderer/styles.css:8206` — `live-token-rate-flash`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L8206)
