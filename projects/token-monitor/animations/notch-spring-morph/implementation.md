# 实现原理

主进程闭式解析弹簧（持续时间按 1/120s 步长动态求误差 <0.001 稳定点，故 `duration_ms` 保持 `null`）配合渲染器单帧握手，避免原生遮罩队列堆积；全部动画值经 CSS 变量写入，杜绝每帧读取 `getComputedStyle` 回流。

## 生命周期与快速触发

任意时刻反向触发直接携带当前瞬时 `velocity` 注入下一组弹簧（展开中途关闭无缝切入临界阻尼 `close`），取消旧 `motionId` rAF，移动期间挂起数据重绘直至落位。

## 框架无关行为

输入：指针移入刘海触发 peek / 悬停延时或点击滚轮展开 / 离开超过 100ms 或上滑收起。

状态从 `{"progress": 0, "height_pt": 32, "body_opacity": 0, "body_blur_px": 10, "body_inert": true}` 到 `{"progress": 1, "width_pt": 640, "height_pt": 240, "body_opacity": 1, "body_blur_px": 0, "body_inert": false}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：双指垂直滚轮经 Lethargy 惯性滤波（250ms 间隔 / 24pt 距离）触发展开或收起摘要，另配 AppKit 局部横滑切页。

## 无障碍

`prefersReducedMotion()` 开启时跳过弹簧与原生声波直达终态；静默态 `.notch-body` 设 `inert` 与 `visibility: hidden`。

## 性能（静态分析，无 FPS 或内存实测）

单帧在途防背压、静默态停用 `drop-shadow`/`blur` 并暂停全部动画；展开瞬间驱动 `blur(10px)` 与原生玻璃重裁切开销较高，须在 macOS 实机验证帧率。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/notch/controller.js:46` — `NOTCH_SPRINGS.open`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/controller.js#L46)
- [`src/electron/notch/controller.js:47` — `NOTCH_SPRINGS.close`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/controller.js#L47)
- [`src/electron/notch/controller.js:48` — `NOTCH_SPRINGS.peek`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/controller.js#L48)
- [`src/electron/notch/controller.js:49` — `NOTCH_SPRINGS.unpeek`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/controller.js#L49)
- [`src/electron/notch/geometry.js:21` — `NOTCH_METRICS.overshoot`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/geometry.js#L21)
- [`src/electron/renderer/notch/renderer.js:613` — `content opacity curve`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/notch/renderer.js#L613)
- [`src/electron/renderer/notch/notch.css:124` — `.notch-body blur`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/notch/notch.css#L124)
- [`src/electron/renderer/notch/notch.css:247` — `notch-bar-rise`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/notch/notch.css#L247)
