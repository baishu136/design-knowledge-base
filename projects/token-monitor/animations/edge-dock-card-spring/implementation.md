# 实现原理

将跨窗口几何定位交给解析弹簧，将内容替换交给幽灵克隆淡入，避免高度变化挤压文字排版。Windows 端移动期保持窗口全高并跳过交叉淡出，换取透明 HWND 零卡顿。

## 生命周期与快速触发

快速切换新单元格时把当前瞬时速度注入新弹簧实现连续转向；同卡中途收到数据重绘时继承 `incoming.currentTime` 不重播；跳至第三卡立即销毁旧幽灵防止叠影。

## 框架无关行为

输入：指针在 Edge Dock 单元格间切换、首次弹出/收回详情卡、唤醒轨道或常驻模式冷启动展开。

状态从 `{"card_geometry": "previous {x,y,width,height,tailY} + initialVelocity", "incoming_opacity": 0, "rail_shift_px": 14}` 到 `{"card_geometry": "target bounds, velocity 0", "incoming_opacity": 1, "ghost_removed": true, "rail_shift_px": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：支持按住轨道拖拽调整垂直位置与跨边吸附（拖动期轮询提速至 16ms）。

## 无障碍

`reducedMotion()` 开启时窗口直达终态透明度、`cardSwitch` 返回 `null`、`dock.css` 停用根节点及全部子动画。

## 性能（静态分析，无 FPS 或内存实测）

Windows HostBackdrop 跟随约有 1 帧滞后换取零撕裂，实际视觉顺滑度需在 Windows 11 实机复核。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/cardSpring.js:3` — `CARD_MOVE_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/cardSpring.js#L3)
- [`src/electron/cardSpring.js:4` — `CARD_SPRING`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/cardSpring.js#L4)
- [`src/electron/cardMotion.js:3` — `CARD_FRAME_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/cardMotion.js#L3)
- [`src/electron/cardMotion.js:4` — `CARD_FRAME_STALE_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/cardMotion.js#L4)
- [`src/electron/cardWindow.js:3` — `CARD_FADE_IN_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/cardWindow.js#L3)
- [`src/electron/cardWindow.js:4` — `CARD_FADE_OUT_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/cardWindow.js#L4)
- [`src/electron/renderer/cardSwitch.js:61` — `cardSwitch timing`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/cardSwitch.js#L61)
- [`src/electron/edgeDock/controller.js:58` — `RAIL_UNFURL_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/edgeDock/controller.js#L58)
- [`src/electron/renderer/edgeDock/dock.css:1064` — `.edge-dock-root.is-revealing`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/edgeDock/dock.css#L1064)
- [`src/electron/renderer/edgeDock/dock.css:1071` — `--edge-dock-unfurl-feather`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/edgeDock/dock.css#L1071)
