# 实现原理

`WeakMap` 管理包裹节点与运动状态 + `batch()` 批处理读写分离 + `ResizeObserver` 刷新；静止态刻意不设 `translate3d(0,0,0)` 避免长列表常驻多余合成层。

## 生命周期与快速触发

滑行中容器尺寸或文本改变时，从当前 `offset` 按 100 px/s 重算剩余时长平滑续跑；`mouseleave` 或节点离屏立即清定时器/rAF 并清空内联 `transform`。

## 框架无关行为

输入：指针 `mouseenter` 溢出元素（`distance > 1px`）驻留 240ms 后开始；`mouseleave` 复位。

状态从 `{"transform": "none", "fade_mask_right_px": 24, "will_change": "auto"}` 到 `{"transform": "translate3d(-distance px, 0, 0)", "fade_mask_cleared_at_end": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：减弱动效态（`.is-overflow-static`）启用 `overflow-x: auto`，允许触控板/滚轮手动横滑查看全文。

## 无障碍

`prefersReducedMotion()` 开启时禁止自动滚动且主动移除原生 `title` 属性，改为自主手动滚动查看全文。

## 性能（静态分析，无 FPS 或内存实测）

静止零合成层分配极大节省长列表内存；单行运行中每帧 `update()` 读取 `getBoundingClientRect()` 在高刷屏下有微小同步测量成本，待实机核验。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/overflowText.js:39` — `duration 100px/s`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/overflowText.js#L39)
- [`src/electron/renderer/overflowText.js:47` — `reduced motion static fallback`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/overflowText.js#L47)
- [`src/electron/renderer/overflowText.js:141` — `hover start delay`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/overflowText.js#L141)
- [`src/electron/renderer/styles.css:9098` — `.fade-overflow.has-overflow-fade`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L9098)
- [`src/electron/renderer/styles.css:9099` — `fade mask 24px`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L9099)
