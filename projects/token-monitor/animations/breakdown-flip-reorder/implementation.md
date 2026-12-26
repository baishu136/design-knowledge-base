# 实现原理

硬预算门控（`MAX_ANIMATED_BREAKDOWN_ROWS = 40`）+ WAAPI FLIP + 单 rAF 调度多行数字 + GPU `scaleX` 占比条，将布局读取与样式写入严格分层。

## 生命周期与快速触发

中途再次刷新时 `capture()` 直接读取在途行实时 `getBoundingClientRect().top` 与 `fillWidth / trackWidth` 作为新起点，实现零跳变平滑重定向；目标未变则跳过。

## 框架无关行为

输入：快照更新引起排名/数值变化或切换周期（`synchronized: true`）。

状态从 `{"moved_translate_y_px": "deltaY (|deltaY| > 0.5)", "entering_opacity": 0, "entering_translate_y_px": 7, "bar_scale_x": "previousScale or 0"}` 到 `{"moved_translate_y_px": 0, "entering_opacity": 1, "entering_translate_y_px": 0, "bar_scale_x": "var(--bar-scale)"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

`reducedMotion()` 开启时 `select()` 返回 `null` 彻底跳过 FLIP，CSS 将 `.bar-fill` 过渡置 `none`。

## 性能（静态分析，无 FPS 或内存实测）

40 行硬上限避免百条会话同步回流风暴；全程仅动 `transform`/`opacity`/`scaleX`，无逐帧布局重排。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/breakdownRenderPolicy.js:12` — `MAX_ANIMATED_BREAKDOWN_ROWS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/breakdownRenderPolicy.js#L12)
- [`src/electron/renderer/breakdownMotion.js:105` — `FLIP reorder animate`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/breakdownMotion.js#L105)
- [`src/electron/renderer/breakdownMotion.js:110` — `enter stagger`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/breakdownMotion.js#L110)
- [`src/electron/renderer/breakdownMotion.js:114` — `enter animate`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/breakdownMotion.js#L114)
- [`src/electron/renderer/rowNumberMotion.js:86` — `rowNumberMotion default duration`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/rowNumberMotion.js#L86)
- [`src/electron/renderer/styles.css:6518` — `.bar-fill`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L6518)
