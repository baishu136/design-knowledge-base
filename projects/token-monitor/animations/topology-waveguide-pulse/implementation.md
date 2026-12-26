# 实现原理

纯 Canvas 2D 弧长参数化波导光束 + CSS `@keyframes` 同源时钟接力；脉冲长度（0.85–1.15×）与能量（0.82–1.12×）按实时 tok/s 经 `smoothstep(0, 160)` 调制；多工具混边采用端点 20% 保色分段避免渐变发灰。

## 生命周期与快速触发

拓扑更新 `update(nextEdges, view)` 立即取消休眠计时、按最新 DPR（上限 3）重设画布并无缝接入新链路；无活跃边或滚出视口立即停帧。

## 框架无关行为

输入：Dashboard 拓扑视图在视口内可见且存在活跃数据流边（`edges.length > 0`）。

状态从 `{"local_phase": 0, "fade_in_end": 0.025, "origin": "source port"}` 到 `{"travel_end": 0.22, "beam_end": 0.25, "overshoot_span_ratio": 0.23, "idle_sleep_share": 0.75}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

`dashboard.css` 在 `data-reduce-motion="on"` 与 `prefers-reduced-motion: reduce` 下彻底关闭全部端口与扫光关键帧，Canvas 层通过 `paused()` 停帧清空脉冲仅留静态连线。

## 性能（静态分析，无 FPS 或内存实测）

用 4 层同轴描边规避 `shadowBlur`、用 75% 休眠间隙与 `IntersectionObserver` 杜绝空刷；高节点数下逐帧线性渐变创建成本待实机基准测试。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/dashboard/topologyBeams.js:20` — `TRAVEL_END`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/topologyBeams.js#L20)
- [`src/electron/renderer/dashboard/topologyBeams.js:21` — `FADE_IN_END`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/topologyBeams.js#L21)
- [`src/electron/renderer/dashboard/topologyBeams.js:22` — `BEAM_END`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/topologyBeams.js#L22)
- [`src/electron/renderer/dashboard/topologyBeams.js:79` — `waveState easing`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/topologyBeams.js#L79)
- [`src/electron/renderer/dashboard/topologyBeams.js:100` — `waveProfile`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/topologyBeams.js#L100)
- [`src/electron/renderer/dashboard/topologyBeams.js:239` — `durationMs`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/topologyBeams.js#L239)
- [`src/electron/renderer/dashboard/topologyBeams.js:60` — `rate saturation`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/topologyBeams.js#L60)
- [`src/electron/renderer/dashboard/dashboard.css:1062` — `--topo-dur`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/dashboard.css#L1062)
