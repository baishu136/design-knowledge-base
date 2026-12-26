# token-monitor 动画复核 · 2026-12-26

基线 [`3b2f86ce0143`](https://github.com/Javis603/token-monitor/tree/3b2f86ce0143827fde93683bbb5ed8d81727efe7) · 复核 main [`3b2f86ce0143`](https://github.com/Javis603/token-monitor/tree/3b2f86ce0143827fde93683bbb5ed8d81727efe7)。首次建档即以固定提交按 Git 树校验全部 2,439 个文件；解析弹簧动态时长与未显式传入 WAAPI easing 的轨道严格保持 null。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [四通道二阶物理数字滚轮动效（9911）](../animations/numeric-glyph-roll/README.md) | `3b2f86ce0143` | 相同 | 复现 650 ms 四通道二阶阻尼滚轮（位置 0.55/0.353 s）、150 ms 空间波浪与 420 ms 四次缓出计数模式，独立 Web 重写。 |
| [刘海四态解析弹簧展开与焦散渐显（9912）](../animations/notch-spring-morph/README.md) | `3b2f86ce0143` | 相同 | 复现四态解析弹簧（open 0.45/0.62、close 0.42/1、peek 0.32/0.68）、10 px 焦散渐显与 7 日柱错峰；动态时长保持 null，不含 AppKit 遮罩。 |
| [贴边停靠详情卡跨窗解析弹簧与幽灵交叉淡入（9913）](../animations/edge-dock-card-spring/README.md) | `3b2f86ce0143` | 相同 | 复现 0.5 s / 0.86 跨窗定位弹簧（上限 650 ms）、160 ms 幽灵交叉淡入与 160 ms 悬浮胶囊变形，单页近似三窗体宿主。 |
| [高密度明细行 FLIP 重排、错峰入场与条形缩放（9914）](../animations/breakdown-flip-reorder/README.md) | `3b2f86ce0143` | 相同 | 复现 280 ms WAAPI FLIP 换位、240 ms 入场 18 ms 错峰（7 px 上浮）与 420 ms 占比条同步缩放，不含 40 行超大规模数据。 |
| [仪表盘多设备拓扑波导光束与节点接力扫光（9915）](../animations/topology-waveguide-pulse/README.md) | `3b2f86ce0143` | 相同 | 复现 2900 ms 拓扑波导周期、TRAVEL_END=0.22 / BEAM_END=0.25、偏态钟形波峰与 4 层无 shadowBlur 同轴描边。 |
| [实时 Token 速率单调保形 SVG 路径插值与脉冲点（9916）](../animations/live-rate-sparkline-morph/README.md) | `3b2f86ce0143` | 相同 | 复现单调保形三次贝塞尔（inset 0.14）500 ms 路径插值、480 ms 终点脉冲与 620 ms 闪电柔光；WAAPI 未显式传 easing 保持 null。 |
| [恒速悬停溢出文字跑马灯与无障碍手动降级（9917）](../animations/hover-overflow-marquee/README.md) | `3b2f86ce0143` | 相同 | 复现 240 ms 悬停起动、100 px/s 恒速左移、尾端自动撤除 24 px 渐隐遮罩与减动下手动横滑降级。 |
| [GPU 粒子星云变形剧场（9918）](../animations/recap-particle-theatre/README.md) | `3b2f86ce0143` | 相同 | 数千发光粒子在星云球体、数据环轨、螺旋星系与高速隧道四幕间无积分纯函数变形飞行，叠加多层辉光扩散与速度拖影。 |
| [软 3D 熏黑水晶活跃天际线（9919）](../animations/activity-skyline-3d/README.md) | `3b2f86ce0143` | 相同 | 零 WebGL 依赖纯 Canvas 2D 投影 53×7 柱状晶体活跃天际线，支持惯性轨道拖拽、滚轮缩放与三机位（等轴/天际/俯视）平滑切换。 |
| [字形六边形点阵聚拢粒子（9920）](../animations/recap-invite-particle-gather/README.md) | `3b2f86ce0143` | 相同 | 以 4× 离屏画布采样目标字形生成六边形晶格点阵与边缘高亮，数千微粒在 1800 ms 内带正弦漂移汇聚成清晰发光字符。 |
| [配额同步回满与幽灵残影衰减（9921）](../animations/quota-reset-and-ghost-drain/README.md) | `3b2f86ce0143` | 相同 | 扣减配额时留下一条缓慢追赶的幽灵残影条直观表达消耗量；周期重置时多行同步按动态时长（900 + 7×Δ）平滑回满并在到达前 252 ms 点亮完成辉光。 |
| [三模式指针拖拽重排引擎（9922）](../animations/pointer-drag-reorder-engine/README.md) | `3b2f86ce0143` | 相同 | 同一套纯几何指针求解器同时驱动纵向列表、横向条带与折行 Flex 网格三模式平滑拖拽重排，超过 4 px 门槛才激活以免误吞点击。 |
