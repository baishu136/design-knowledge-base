# 覆盖范围与后续任务

状态：首轮核心系统完成建档；不是全量细读完成。全仓词法候选扫描共369条命中，非test/fixture/stories命中360条；同一动画可有多个命中，import也可能命中，禁止把这两个数当动画数量。

| 优先级 | 任务 | 验收条件 |
|---|---|---|
| P1 | 生产回调剥离 | 移除画廊展示专用的自动复位定时器（如 Hold to Confirm 1800ms / Swipe 1600ms），接入真实异步成功/失败状态机 |
| P1 | 浏览器与触控实测 | 在 iOS Safari / Android Chrome 验证 Pointer Capture、touch-action 滚动仲裁、View Transitions API 与 Shadow DOM 读屏表现 |
| P2 | 其余原创条目 | 继续逐项建档其余 30 款原创交互控件（如 Magnetic Pull、Flip Card、Elastic Slider 等）与 17 款原创纯 CSS 加载器 |
| P2 | 合规复核 | 严格保持与 gallery/fluent-ui、gallery/astryx 及 Geist OFL-1.1 字体的目录与许可隔离 |

检索[候选清单](references/animation-discovery.json)，按path与categories去重后挑选。每增加一个条目必须真实阅读实现、绑定固定Commit、补sources和许可证；发现不存在某类型不创建占位动画。当前未建立录屏/截图目录，因为没有真实运行素材。
