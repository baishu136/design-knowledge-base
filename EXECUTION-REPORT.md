# 执行报告

完成A扫描、B核心设计系统、C代表组件/动画、E跨项目总结、F索引与调用协议。D 验证包括源码、路径、参数、三个数值内核、Web 参考页专项与逐组件离线浏览器操作，原生视觉验证未完成。G自动审计结果见VALIDATION.md。全仓扫描不是全仓逐项细读，未提取范围保留BACKLOG。

## 动画复核

[2026-12-14 逐项复核和演示清单](shared/comparisons/motion-review-20261214.md)记录复核版本、已有动画偏差、7 个新增入口和设备待验项。下表按初始项目基线汇总，增量资源以各自的来源提交为准。

## 分析快照与数量

- auto-animate：0.11.0 / `cdaef5660220f562770f84fec6733a13b97438e8`；组件1、动画3、Token记录10、扫描文本源文件168、候选命中140。
- cherry-studio：2.2.2 / `c3263227592ad14313da2b4153bf88502c466454`；组件4、动画10、Token记录572、扫描文本源文件9949、候选命中1130。
- cherry-studio-app：0.5.5 / `e6d157d2ea604ef65d38ca14e88ba92de706ad8a`；组件5、动画10、Token记录278、扫描文本源文件3703、候选命中534。
- cyime：1.16.13 / `d989f28c0360387ee625e99d62989c4d8768835c`；组件6、动画9、Token记录32、扫描文本源文件2808、候选命中1633。
- driver-js：1.14.0 / `7c442ae7e2722585de297ffe97b6e3e99e951b45`；组件1、动画2、Token记录15、扫描文本源文件202、候选命中425。
- droiddeck：0.7.1 / `f65e7a3d436bee56f32626dc3536708d12e43162`；组件7、动画14、Token记录87、扫描文本源文件2112、候选命中1458。
- embla-carousel：9.0.0-rc04 / `c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd`；组件1、动画2、Token记录12、扫描文本源文件2730、候选命中3420。
- fluid-slider-android：0.3.1 / `20ff3c9bc3e78ded1628053b6f1781ebca4e598d`；组件1、动画2、Token记录14、扫描文本源文件30、候选命中142。
- flutter-slidable：5.3.0 / `1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c`；组件1、动画4、Token记录10、扫描文本源文件60、候选命中565。
- fs-pager-view：0.8.3 / `f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48`；组件2、动画7、Token记录23、扫描文本源文件39、候选命中308。
- ghost-downloader-3：4.7.1 / `17b7576163af86ffad8d98210b7c6e95df344d3d`；组件6、动画6、Token记录32、扫描文本源文件759、候选命中226。
- lilt：v0.2.0 / `3dbdc3fa38260fbc0f96e63da114f181bd12f072`；组件16、动画14、Token记录57、扫描文本源文件126、候选命中1413。
- mihon：0.21.3 / `4823ba69ca65fa707fb89406f3a4c43c9e0053dd`；组件4、动画10、Token记录79、扫描文本源文件1188、候选命中202。
- number-flow：0.6.2 / `41c1be83b2180b28a4e56c42a8fea37f4cdaad63`；组件1、动画2、Token记录8、扫描文本源文件231、候选命中281。
- panzoom：4.6.2 / `1c8de6bc5d644419f22319243cb013aa2dda9ef7`；组件1、动画2、Token记录10、扫描文本源文件44、候选命中6。
- paper-onboarding：6.1.5 / `6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca`；组件1、动画3、Token记录15、扫描文本源文件26、候选命中210。
- rough-notation：0.5.1 / `668ba82ac89c903d6f59c9351b9b85855da9882c`；组件1、动画3、Token记录9、扫描文本源文件6、候选命中62。
- smooth-option-switcher：1.0.0 / `190a9fca0dcaed44767b723cfc2edb179d6dfdc8`；组件2、动画3、Token记录54、扫描文本源文件15、候选命中79。
- sonner：2.0.8 / `0d32cb4cdab9bba16d373bd2b73450c1ae4a321b`；组件1、动画2、Token记录12、扫描文本源文件18、候选命中175。
- token-monitor：0.114.0 / `3b2f86ce0143827fde93683bbb5ed8d81727efe7`；组件6、动画12、Token记录32、扫描文本源文件1987、候选命中1727。
- ui-moments：0.1.0 / `a82d4693aa965034e676f0abf3bd4fcbdac8243c`；组件6、动画13、Token记录36、扫描文本源文件122、候选命中369。
- uiverse-galaxy：archive-adbd2adde0a2 / `adbd2adde0a299a3956ea288fb444ec01891ca41`；组件6、动画23、Token记录28、扫描文本源文件3803、候选命中14086。

Token数量包含主题分项与原始CSS声明，不等于独立语义角色数。候选命中可能含imports、测试与重复实现，不等于动画数量。version字段为该Commit中的项目声明版本，并不表示分析对象恰为同名release tag。

## 设计特征与优先阅读

- Cherry Mobile：自有语义Token、品牌红与动作绿分离；优先menu-panel的退出保留/测量与foil-loader的时钟/无障碍/后台暂停。
- Mihon：Material多主题/AMOLED与沉浸阅读；优先reader-bars并行轨道、fast-scroller的placement/collectLatest、adaptive-sheet嵌套滚动。
- Cherry Desktop：多栏空间协商与键盘交互；优先resource-pane拖动0ms策略、Dialog Presence/焦点、smooth-scroll取消与动态目标。
- DroidDeck：触摸/手柄共用的游戏UI；优先focus-glide保留速度/边缘先后、launch-flood覆盖门槛回调、lift-sheet手势滞回、ThemeColors渐变校正。
- Smooth Option Switcher 以原生单选驱动嵌套的方案与周期。先看 [submenu-expand](projects/smooth-option-switcher/animations/submenu-expand/README.md) 和 [点击区域实测](projects/smooth-option-switcher/references/browser-checks.md)，再看双滑块的坐标系。

- Lilt 以单个反色焦点、按键所有权和偏移绘制服务小屏。先看 [四边追踪](projects/lilt/animations/cursor-glide/README.md)、[滚动错峰](projects/lilt/animations/scroll-wave/README.md)和[长按确认](projects/lilt/animations/hold-confirm/README.md)。16 个组件分别配有独立 HTML，[Go 双边数值例](projects/lilt/animations/cursor-glide/examples/README.md)未编译。默认分支 dev 在扫描时仅多出 README 变化，因此采用 main 对应的 v0.2.0。
- Uiverse Galaxy 是 3,802 份无 JS 纯 CSS/Tailwind 社区片段库。先看 [3D 推按](projects/uiverse-galaxy/animations/pushable-depth-press/README.md) 与 [字母波浪下划线](projects/uiverse-galaxy/animations/wave-label-underline-reveal/README.md)，复用前须落实样式隔离、隐藏表单键盘聚焦修复与减少动态覆盖。
- UI Moments 以无彩极简美学提供 36 款零依赖原创触觉控件与 18 款纯 CSS 加载器。先看 [果冻定向拉伸](projects/ui-moments/animations/jelly-directional-stretch/README.md)、[机械卡位拨盘](projects/ui-moments/animations/detent-spring-dial/README.md) 与 [速度阈值滑动确认](projects/ui-moments/animations/swipe-velocity-confirm/README.md)，严守与 Geist OFL-1.1 及第三方示例的边界。
- Ghost Downloader 3 以 PySide6 + Fluent Design 构建跨平台高速下载工作台。先看 [亚克力通知栈](projects/ghost-downloader-3/animations/popup-slide-stack/README.md) 与 [分片进度补间](projects/ghost-downloader-3/animations/segmented-progress-easing/README.md)；凡委托外部 `pyside6-fluent-widgets` 的曲线参数保持 `null`，桌面主线与 `android/` 子工程严格分域。
- CyIME 为基于 Rime 的 Android 多形态离线中文输入法。先看 [键帽 Hermite 压弹微光](projects/cyime/animations/keycap-hermite-press-glow/README.md)、[键缝光网脉冲](projects/cyime/animations/key-gap-light-network-pulse/README.md) 与 [三态悬浮键盘容器](projects/cyime/components/tri-state-floating-keyboard-container/README.md)，注意 API 33+ AGSL 降级与商标/模型合规边界。
- Token Monitor 为零前端框架多形态 AI Token 监控桌面应用（v0.114.0）。先看 [四通道物理数字滚轮](projects/token-monitor/animations/numeric-glyph-roll/README.md)、[贴边凹弧停靠轨](projects/token-monitor/components/edge-dock-rail-and-card/README.md)、[灵动刘海面板](projects/token-monitor/components/macos-notch-panel/README.md) 与 [拓扑波导光束](projects/token-monitor/animations/topology-waveguide-pulse/README.md)，严守 OS 原生桥接、厂商商标与官网 Commons Clause 边界。

## 示例和验证

当前合计 22 个项目、80 个组件、156 组动画、1425 条 Token。共 170 组示例。[组件总览](demos.html)覆盖 80 个组件、79 个 HTML 文件。[两级预览](previews/README.md)合计 236 个独立代号与 158 份演示文件。各动画的触发和复用入口见项目清单。[预览验证记录](preview-validation.json) · [156 组 Web 动图的来源与哈希](previews/recordings.json)。见[浏览器逐项检查](component-validation.json)。浏览器交互验证不改变原生应用运行状态。以下 [Web 独立示例](projects/smooth-option-switcher/animations/primary-glide/examples/README.md)通过 Chromium 156 的键盘、快速重开、减少动态和窄屏检查。两份上游参考页也实际运行过。上游验证脚本三次运行两次通过，一次在保留年付断言失败。无障碍版仅验证部分键盘与样式行为，未测读屏。

10组adapted示例：Mihon2、Mobile3、Desktop2、DroidDeck3。Node验证Desktop scroll-controller（移动目标/取消/替换/卸载/DOM消失/一帧边界）、Mobile loader-clock（delta上限、停用复位、周期wrap）与DroidDeck focus-spring（多模拟步长收敛、保留速度、重定向、scale0、dt上限和临界阻尼近似）。这是数值/生命周期模型运行，不是UI运行。

原有动画示例中还有 7 组未编译/未运行：4份Compose、2份React Native、1份React/CSS。没有Android/iOS/Electron/Qt桌面应用安装、实机截图或录屏，也没有FPS/GPU/内存数据。除 Smooth Option Switcher 外的十个上游项目均保持 runtime_verified=false。Web 独立演示实测范围通过 component-validation.json 与 preview-validation.json 单独留档。

## 可维护资产

根入口README→CATALOG/AGENTS→项目overview→spec→examples→source-reference/source-map；生成工具与schemas可持续复核固定来源。原始源码独立保存，未修改或执行安装脚本；根LICENSE文本随各项目资料保存，摘录和改编许可证保留在各文件头。

配套Skill位于skills/design-knowledge-base，支持本机绑定和按需检索；它是知识库使用工具，不改变原项目验证状态。行为检查见tools/check-skill.py，语法/frontmatter检查使用Codex skill-creator的quick_validate.py。

具体剩余任务在各项目BACKLOG；核心资产已交付，不宣称完整设计历史、所有依赖默认值、所有动画类型与设备行为均已分析。
