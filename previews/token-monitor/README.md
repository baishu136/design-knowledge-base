# Token Monitor · 交互预览

[全部项目](../README.md) · [在线体验](https://baishu136.github.io/design-knowledge-base/previews/#token-monitor) · [离线打开](../index.html#token-monitor) · [项目知识库](../../projects/token-monitor/README.md)

点击名称或动图即可在线操作。GIF 录自本库独立 Web 演示，经过采样和停帧，不能用于判断原生时长。右侧提供说明及本地文件。

## 组件

| 在线体验 | 如何操作 | 资料 |
|---|---|---|
| [贴边凹弧停靠轨与弹出详情卡（9601）](https://baishu136.github.io/design-knowledge-base/previews/#9601) | 切换轨道单元格观察详情气泡与尖尾经闭式阻尼弹簧（0.5s / 0.86）定位与 160 ms 交叉淡入；支持切换悬浮胶囊与拉手收缩。 | [说明](../../projects/token-monitor/components/edge-dock-rail-and-card/README.md) · [文件](../../projects/token-monitor/components/edge-dock-rail-and-card/examples/demo.html) |
| [灵动刘海交互面板（9602）](https://baishu136.github.io/design-knowledge-base/previews/#9602) | 在静默、悬停微探头与展开态间切换，观察欠阻尼展开（0.45 / 0.62）与临界阻尼收起（0.42 / 1.0）、10 px 渐清晰模糊与三页切换。 | [说明](../../projects/token-monitor/components/macos-notch-panel/README.md) · [文件](../../projects/token-monitor/components/macos-notch-panel/examples/demo.html) |
| [原生代理可搜索无障碍下拉选择器（9603）](https://baishu136.github.io/design-knowledge-base/previews/#9603) | 点击或按空格打开拥有 12 项的模型选择器（达 ≥12 阈值自动激活搜索），支持方向键、回车、Esc 与表单禁用/无效态。 | [说明](../../projects/token-monitor/components/accessible-searchable-select/README.md) · [文件](../../projects/token-monitor/components/accessible-searchable-select/examples/demo.html) |
| [实时 Token 速率波形卡片（9604）](https://baishu136.github.io/design-knowledge-base/previews/#9604) | 推送新采样观察单调保形三次贝塞尔（inset 0.14）500 ms 路径平滑推进与 480 ms 终点脉冲；点击读数可在 tok/s 与 TPM 燃速间切换。 | [说明](../../projects/token-monitor/components/live-token-rate-card/README.md) · [文件](../../projects/token-monitor/components/live-token-rate-card/examples/demo.html) |
| [跨顶层叠层悬浮滚动条（9605）](https://baishu136.github.io/design-knowledge-base/previews/#9605) | 滚动列表或点击按钮，观察不占宽度的 10 px 叠层滚动条显现、悬停/拖拽 120 ms 由 40% 扩至 65% 与 800 ms 自动淡隐。 | [说明](../../projects/token-monitor/components/top-layer-overlay-scrollbar/README.md) · [文件](../../projects/token-monitor/components/top-layer-overlay-scrollbar/examples/demo.html) |
| [顶层浮层局部 SVG 高斯模糊遮罩（9606）](https://baishu136.github.io/design-knowledge-base/previews/#9606) | 打开顶层菜单观察仅被浮层覆盖的下层卡片应用 stdDeviation=6 SVG 局部高斯模糊，未遮挡区域保持锐利；开启降透明即卸载滤镜。 | [说明](../../projects/token-monitor/components/scoped-svg-content-blur/README.md) · [文件](../../projects/token-monitor/components/scoped-svg-content-blur/examples/demo.html) |

## 动画

| 动图预览 | 在线体验与操作 | 资料 |
|---|---|---|
| [![四通道二阶物理数字滚轮动效（9911） 的独立 Web 演示](9911.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9911) | [四通道二阶物理数字滚轮动效（9911）](https://baishu136.github.io/design-knowledge-base/previews/#9911)<br>切换 Token 读数，观察左到右 150 ms 空间波浪、四通道二阶阻尼滚轮（位置 0.55/0.353 s 过冲 + 模糊缩放）与连续快切打断。 | [说明](../../projects/token-monitor/animations/numeric-glyph-roll/README.md) · [文件](../../projects/token-monitor/animations/numeric-glyph-roll/preview/demo.html) |
| [![刘海四态解析弹簧展开与焦散渐显（9912） 的独立 Web 演示](9912.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9912) | [刘海四态解析弹簧展开与焦散渐显（9912）](https://baishu136.github.io/design-knowledge-base/previews/#9912)<br>切换静默/微探头/展开三态，观察欠阻尼展开（0.45/0.62）与临界阻尼收起（0.42/1.0）及 10 px 焦散渐显。 | [说明](../../projects/token-monitor/animations/notch-spring-morph/README.md) · [文件](../../projects/token-monitor/components/macos-notch-panel/examples/demo.html) |
| [![贴边停靠详情卡跨窗解析弹簧与幽灵交叉淡入（9913） 的独立 Web 演示](9913.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9913) | [贴边停靠详情卡跨窗解析弹簧与幽灵交叉淡入（9913）](https://baishu136.github.io/design-knowledge-base/previews/#9913)<br>切换停靠轨单元格或悬浮胶囊，观察 0.5 s / 0.86 解析弹簧滑移与 160 ms 幽灵交叉淡入。 | [说明](../../projects/token-monitor/animations/edge-dock-card-spring/README.md) · [文件](../../projects/token-monitor/components/edge-dock-rail-and-card/examples/demo.html) |
| [![高密度明细行 FLIP 重排、错峰入场与条形缩放（9914） 的独立 Web 演示](9914.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9914) | [高密度明细行 FLIP 重排、错峰入场与条形缩放（9914）](https://baishu136.github.io/design-knowledge-base/previews/#9914)<br>刷新排名快照，观察 280 ms WAAPI FLIP 换位、新行 7 px 上浮 18 ms 错峰入场与 GPU scaleX 占比条同步缩放。 | [说明](../../projects/token-monitor/animations/breakdown-flip-reorder/README.md) · [文件](../../projects/token-monitor/animations/breakdown-flip-reorder/preview/demo.html) |
| [![仪表盘多设备拓扑波导光束与节点接力扫光（9915） 的独立 Web 演示](9915.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9915) | [仪表盘多设备拓扑波导光束与节点接力扫光（9915）](https://baishu136.github.io/design-knowledge-base/previews/#9915)<br>观察 2.9 s 周期内 4 层无模糊波导脉冲沿贝塞尔连线掠过并在 22% 相位点亮节点，随后进入节能休眠；可暂停或调节实时速率。 | [说明](../../projects/token-monitor/animations/topology-waveguide-pulse/README.md) · [文件](../../projects/token-monitor/animations/topology-waveguide-pulse/preview/demo.html) |
| [![实时 Token 速率单调保形 SVG 路径插值与脉冲点（9916） 的独立 Web 演示](9916.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9916) | [实时 Token 速率单调保形 SVG 路径插值与脉冲点（9916）](https://baishu136.github.io/design-knowledge-base/previews/#9916)<br>推送新采样观察 500 ms 单调保形三次贝塞尔路径推进、480 ms 终点脉冲与 620 ms 闪电柔光。 | [说明](../../projects/token-monitor/animations/live-rate-sparkline-morph/README.md) · [文件](../../projects/token-monitor/components/live-token-rate-card/examples/demo.html) |
| [![恒速悬停溢出文字跑马灯与无障碍手动降级（9917） 的独立 Web 演示](9917.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9917) | [恒速悬停溢出文字跑马灯与无障碍手动降级（9917）](https://baishu136.github.io/design-knowledge-base/previews/#9917)<br>悬停或点击按钮触发 240 ms 延迟后的 100 px/s 恒速左移；抵达尾端自动撤去 24 px 渐隐遮罩。减动下改为手动横滑。 | [说明](../../projects/token-monitor/animations/hover-overflow-marquee/README.md) · [文件](../../projects/token-monitor/animations/hover-overflow-marquee/preview/demo.html) |
