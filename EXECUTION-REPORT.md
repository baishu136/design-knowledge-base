# 执行报告

完成A扫描、B核心设计系统、C代表组件/动画、E跨项目总结、F索引与调用协议。D 验证包括源码、路径、参数、三个数值内核、Web 参考页专项与逐组件离线浏览器操作，原生视觉验证未完成。G自动审计结果见VALIDATION.md。全仓扫描不是全仓逐项细读，未提取范围保留BACKLOG。

## 动画复核

[2026-12-14 逐项复核和演示清单](shared/comparisons/motion-review-20261214.md)记录复核版本、已有动画偏差、7 个新增入口和设备待验项。下表按初始项目基线汇总，增量资源以各自的来源提交为准。

## 分析快照与数量

- cherry-studio：2.2.2 / `c3263227592ad14313da2b4153bf88502c466454`；组件4、动画8、Token记录572、扫描文本源文件9949、候选命中1130。
- cherry-studio-app：0.5.5 / `e6d157d2ea604ef65d38ca14e88ba92de706ad8a`；组件5、动画8、Token记录278、扫描文本源文件3703、候选命中534。
- droiddeck：0.7.1 / `f65e7a3d436bee56f32626dc3536708d12e43162`；组件7、动画10、Token记录87、扫描文本源文件2112、候选命中1458。
- lilt：v0.2.0 / `3dbdc3fa38260fbc0f96e63da114f181bd12f072`；组件16、动画14、Token记录57、扫描文本源文件126、候选命中1413。
- mihon：0.21.3 / `4823ba69ca65fa707fb89406f3a4c43c9e0053dd`；组件4、动画8、Token记录79、扫描文本源文件1188、候选命中202。
- smooth-option-switcher：1.0.0 / `190a9fca0dcaed44767b723cfc2edb179d6dfdc8`；组件2、动画3、Token记录54、扫描文本源文件15、候选命中79。

Token数量包含主题分项与原始CSS声明，不等于独立语义角色数。候选命中可能含imports、测试与重复实现，不等于动画数量。version字段为该Commit中的项目声明版本，并不表示分析对象恰为同名release tag。

## 设计特征与优先阅读

- Cherry Mobile：自有语义Token、品牌红与动作绿分离；优先menu-panel的退出保留/测量与foil-loader的时钟/无障碍/后台暂停。
- Mihon：Material多主题/AMOLED与沉浸阅读；优先reader-bars并行轨道、fast-scroller的placement/collectLatest、adaptive-sheet嵌套滚动。
- Cherry Desktop：多栏空间协商与键盘交互；优先resource-pane拖动0ms策略、Dialog Presence/焦点、smooth-scroll取消与动态目标。
- DroidDeck：触摸/手柄共用的游戏UI；优先focus-glide保留速度/边缘先后、launch-flood覆盖门槛回调、lift-sheet手势滞回、ThemeColors渐变校正。
- Smooth Option Switcher 以原生单选驱动嵌套的方案与周期。先看 [submenu-expand](projects/smooth-option-switcher/animations/submenu-expand/README.md) 和 [点击区域实测](projects/smooth-option-switcher/references/browser-checks.md)，再看双滑块的坐标系。

- Lilt 以单个反色焦点、按键所有权和偏移绘制服务小屏。先看 [四边追踪](projects/lilt/animations/cursor-glide/README.md)、[滚动错峰](projects/lilt/animations/scroll-wave/README.md)和[长按确认](projects/lilt/animations/hold-confirm/README.md)。16 个组件分别配有独立 HTML，[Go 双边数值例](projects/lilt/animations/cursor-glide/examples/README.md)未编译。默认分支 dev 在扫描时仅多出 README 变化，因此采用 main 对应的 v0.2.0。

## 示例和验证

当前合计 6 个项目、38 个组件、51 组动画、1127 条 Token。共 73 组示例。[组件总览](demos.html)覆盖 38 个组件、37 个 HTML 文件。[两级预览](previews/README.md)合计 89 个独立代号与 62 份演示文件。各动画的触发和复用入口见项目清单。[预览验证记录](preview-validation.json) · [51 组 Web 动图的来源与哈希](previews/recordings.json)。见[浏览器逐项检查](component-validation.json)。浏览器交互验证不改变原生应用运行状态。以下 [Web 独立示例](projects/smooth-option-switcher/animations/primary-glide/examples/README.md)通过 Chromium 156 的键盘、快速重开、减少动态和窄屏检查。两份上游参考页也实际运行过。上游验证脚本三次运行两次通过，一次在保留年付断言失败。无障碍版仅验证部分键盘与样式行为，未测读屏。

10组adapted示例：Mihon2、Mobile3、Desktop2、DroidDeck3。Node验证Desktop scroll-controller（移动目标/取消/替换/卸载/DOM消失/一帧边界）、Mobile loader-clock（delta上限、停用复位、周期wrap）与DroidDeck focus-spring（多模拟步长收敛、保留速度、重定向、scale0、dt上限和临界阻尼近似）。这是数值/生命周期模型运行，不是UI运行。

原有动画示例中还有 7 组未编译/未运行：4份Compose、2份React Native、1份React/CSS。没有Android/iOS/Electron应用安装、实机截图或录屏，也没有FPS/GPU/内存数据。四个应用与 Lilt 框架保持 runtime_verified=false。Web 实测范围通过 runtime_scope 限定。

## 可维护资产

根入口README→CATALOG/AGENTS→项目overview→spec→examples→source-reference/source-map；生成工具与schemas可持续复核固定来源。原始源码独立保存，未修改或执行安装脚本；根LICENSE文本随各项目资料保存，摘录和改编许可证保留在各文件头。

配套Skill位于skills/design-knowledge-base，支持本机绑定和按需检索；它是知识库使用工具，不改变原项目验证状态。行为检查见tools/check-skill.py，语法/frontmatter检查使用Codex skill-creator的quick_validate.py。

具体剩余任务在各项目BACKLOG；核心资产已交付，不宣称完整设计历史、所有依赖默认值、所有动画类型与设备行为均已分析。
