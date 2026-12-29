# 变更记录

## 2026-12-29 — FSPagerView

新增 iOS 分页器和指示器（3301、3302），九种变换按公式归为七组（3801–3807）。加入横向拖动、半程定格、逐组 GIF 和 [分页选型](shared/comparisons/pager-transforms.md)。源码版本 0.8.3，f90ab7d。浏览器改编不验证 UIKit 运行效果。

## 2026-12-29 — 页面聚焦与文字标注

- 收录 Driver.js 1.14.0 和 Rough Notation 0.5.1，新增 2 个组件、5 组动画、24 条 Token。保留全部既有编号。
- 新增[引导选型](shared/comparisons/guided-attention.md)，记录逐帧几何、半程换卡、阻塞反馈、路径分时与组延迟。

## 2026-12-28 — Flutter 侧滑操作

- 收录 flutter_slidable 5.3.0 的 1 个组件、4 组操作面板轨道与 10 条 Token。[半程对照](shared/comparisons/slide-actions.md)提供可核算的布局样例。

## 2026-12-28 — 原生移动动效

- 新增 Fluid Slider 0.3.1 和 Paper Onboarding 6.1.5，2 个组件、5 组动画、29 条 Token。版本按仓库内的库配置记录。
- 新增可直接拖动的液滴滑条和三轨并行引导页。[跨平台迁移](shared/comparisons/native-mobile-motion.md)记录手势、几何与平台差异。录制素材来自本库浏览器重写。

## 2026-12-28 — 手势导航

- 新增 Embla Carousel 9.0.0-rc04 与 Panzoom 4.6.2，共 2 个组件、4 组动画、22 条参数。保留原有代号。
- 提供吸附、回拉、滚轮焦点与缩放复位的独立演示和录制。[手势选型](shared/comparisons/gesture-navigation.md)说明坐标、节奏与迁移边界。

## 2026-12-28 — 三个 Web 动效库

- 收录 Sonner、Number Flow 与 AutoAnimate，新增 3 个组件、7 组动画、30 个 Token，保留此前编号。
- 通过三个独立 HTML 研究通知栈、数字位移与列表增删重排。动图录自独立示例，上游运行效果待实测。
- 新增[选型与迁移对照](shared/comparisons/web-motion-libraries.md)，列出与已有桌面通知、数字滚轮和 FLIP 排序的差异。

## 2026-12-26 — v0.11 Uiverse 暗黑工作室重做与多引擎交互升维

- **预览门户与组件画廊全面重做（深度对标 Uiverse.io `/elements`）**：
  - 将 [previews/index.html](previews/index.html) 升级为 `#080808` 暗黑工作室架构：无边框通栏顶栏、固定左侧 **13 类 UI 控件类型**（按键、开关、复选与单选、下拉与菜单、卡片、输入框与键盘、滑块与旋钮、加载与进度、弹窗与面板、提示与通知、导航与布局、列表与滚动、文本与视觉）与 11 项目导航栏；**预览网格彻底移除 GIF，通过视口虚拟实时渲染与 `html.is-card` 自适应微舞台让全部卡片直接在网格内即可点击、拖拽与实时交互**，并支持一键合并同源卡片、渲染引擎筛选与舞台极性切换。
  - 详情页升级为 **50% / 50% 分栏交互工作台**：左侧实时舞台支持 HEX 背景读数、暗/亮舞台切换（`#212121` / `#E8E8E8`）、自定义取色器与 `0.25× / 0.5× / 1×` 实时慢放联调；右侧 `#171717` 检视器提供带行号 AI Agent 迁移提示词一键复制、高亮 Spec JSON 规格与原生 PyQt6 启动指引。
  - 同步将 [demos.html](demos.html) 与全部 108 份独立演示外壳（`tools/demos/frame.html`）升级为暗黑工作室视觉，内置慢放倍速与舞台明暗切换，严守零外部依赖、320 px 窄屏无溢出与 `prefers-reduced-motion` 减动零动画约束。
- **非 HTML 友好动画多引擎升维**：
  - **WebGL2 GLSL ES 3.00 实时片元着色器**（内置自动 Canvas 2D 回退）：升级 Cherry Mobile 珠光扫光（`1612`）、CyIME 液态玻璃凸透镜折射与 RGB 色散（`9504`）、DroidDeck 动态 HSV 表面（`4614`）。
  - **高精物理画布与 128×64 硬件屏仿真**：升级全部 17 项 Lilt 为 1-bit OLED 物理点阵荧光屏外壳，升级 CyIME Hermite 压弹示波器（`9811`）、严格网格通道键缝光网（`9812`）、Token Monitor 高 DPI 拓扑波导（`9915`）与 macOS 暗色刘海（`9912`）、Ghost Downloader 3 桌面 Bloom 亚克力背景（`9311`）。
  - **原生 PyQt6 桌面交互程序**：新增 [projects/ghost-downloader-3/native-demos/qt_motion_studio.py](projects/ghost-downloader-3/native-demos/qt_motion_studio.py)，以本机 `PyQt6 6.11.0` 真无边框顶层浮窗与 `QPainter / QPropertyAnimation / QVariantAnimation` 完整覆盖 Ghost Downloader 3 全部 6 组桌面动效（通过离屏 `--self-test` 验证，不改变上游应用 `runtime_verified=false`）。
- 保留全部 154 个四位固定代号不变，重新录制全库 86 组动图并通过全量 Chromium 实测与 `validate.py` 审计。

## 2026-12-26 — v0.10 收录 Uiverse Galaxy、UI Moments、Ghost Downloader 3、CyIME 与 Token Monitor

- 新增五个固定提交只读快照（全部通过 Git Blob SHA-1 完整校验）：
  - **Uiverse Galaxy**（`uiverse-io/galaxy` @ `adbd2adde0a2`，MIT）：6 组件、7 动画、28 条 Token 样本与全仓 3,802 份无脚本片段定量无障碍审计（代号 `7101`–`7106`、`7611`–`7617`）。
  - **UI Moments**（`guanmo-ai/ui-moments` @ `a82d4693aa96`，MIT 原创核心，排除 Geist OFL-1.1 与 Astryx/Fluent 第三方示例）：6 组件、8 动画、36 条 Token 与共享解析弹簧/橡皮筋引擎（代号 `8101`–`8106`、`8611`–`8618`）。
  - **Ghost Downloader 3**（`XiaoYouChR/Ghost-Downloader-3` @ `17b7576163af`，GPL-3.0 桌面主线）：6 组件、6 动画、32 条 Token；凡委托外部 `pyside6-fluent-widgets` 的动画参数保持 `null`，桌面与 `android/` 子工程严格分域（代号 `9101`–`9106`、`9311`–`9316`）。
  - **CyIME**（`Cyletix/CyIME` @ `d989f28c0360`，GPL-3.0，保留商标与非商用模型边界）：6 组件、7 动画、32 条 Token，覆盖三态悬浮键盘、WCAG 4.5:1 自保玻璃与 AGSL 液态透镜、Hermite 压弹微光、键缝光网与离线实时字幕（代号 `9501`–`9506`、`9811`–`9817`）。
  - **Token Monitor**（`Javis603/token-monitor` @ `3b2f86ce0143`，MIT 桌面主体，排除第三方商标、Basil CC-BY-4.0 与官网 Commons Clause 资产）：6 组件、7 动画、32 条 Token，覆盖贴边凹弧 Edge Dock、macOS 灵动刘海 Notch、原生代理可搜索选择器、实时速率保形曲线、跨顶层滚动条、局部 SVG 高斯模糊、四通道物理数字滚轮、40 行 FLIP 重排与 2.9 s 拓扑波导光束（代号 `9601`–`9606`、`9911`–`9917`）。
- 为全部 30 个新增组件与 16 组独立动画编写零外部依赖离线 HTML 演示（另 19 组动画通过 `SHARED` 复用同项目组件演示），保留既有 89 个四位代号不变，全库扩展至 11 个项目、68 个组件、86 组动画、154 个固定代号。
- 补齐 35 组新增动画的源码正则数值证据绑定、Chromium 交互/窄屏/减动测试、全量 86 组动图重录与 Skill 检索同步。五个新增上游项目均保持 `runtime_verified=false`，Web 演示验证单独留档。

## 2026-12-22 — 收录守拙鼠标动效 Skill

- 固定 [上游提交](https://github.com/Shouzhuo03/Shouzhuo-Cursor-Skill/tree/11b47c5bc76b273637f8d7f19588209e69469c05)，保留全部 35 个文件。新增 [演示入口](skills/cursor.html) 与技能索引。Node 24.19.0 执行上游 37 项测试通过。

## 2026-12-14 — v0.9 动画复核与校准

- [六个项目逐项复核](shared/comparisons/motion-review-20261214.md)，保留 44 个原编号。加入图标替换、额度弧、预测返回、笔记更新、搜索展开、阶梯菜单和焦点起跳。
- 校准 13 组已有演示，增加手势、采样、显隐、弹簧与中间帧验证。共 51 组动画、38 个组件，89 个代号可直接访问。
- 每组动画按实际提交追踪证据，保留项目基线、对照版本和变动候选，重新录制独立 Web 动图。

## 2026-12-13 — v0.8 GitHub 在线预览

- 启用 GitHub Pages，提供按项目与四位代号进入的交互页面，保留离线 HTML。
- 为 44 组动画录制独立 Web 演示动图，在项目清单和动画 README 中内嵌。录制脚本、原 HTML 和 GIF 通过哈希关联。

## 2026-12-13 — v0.7 数字代号与两级预览

- 为 38 个组件与 44 组动画分别分配固定四位代号。新增项目清单、逐项 HTML 入口和离线检索页。README 的预览列直达对应项目。
- 补齐 18 个独立动画演示。保留已有交互示例和技术栈实现，记录共用页面的触发方法。Skill 可通过代号查找或解析原资源。
- 新增路径、代号、交互与文件哈希审计。浏览器演示和上游代码的验证状态分别记录。

## 2026-12-13 — v0.6 Lilt

- 加入 Lilt v0.2.0 / 3dbdc3fa3826。收录 16 个组件、13 组动画、57 条 Token、16 个独立离线 HTML 和一个 Go 数值示例。
- 对照指数追踪、弹簧、匀速和正弦轨道，补全按键捕获、异步回滚、小屏缩放、许可证及参数验证。
- 更新总览、Skill、跨项目对照与测试。Go 示例、上游运行和硬件验证仍待完成。

## 2026-12-13 — v0.5 组件 HTML 演示

- 为 Cherry Studio Mobile、Mihon、Cherry Studio Desktop、DroidDeck 的 20 个组件各新增独立离线 HTML。保留双层选择器共用演示，覆盖 22 个组件。
- 新增 demos.html 总览，通过组件 README、项目导航、规格与索引都可定位 HTML。
- AGENTS.md、维护流程、Schema、自动审计和 Chromium 场景检查同步要求组件演示。原生验证范围保持不变。

## 2026-12-13 — v0.4 Smooth Option Switcher

- 加入 1.0.0 / 190a9fca0dca 的 Web 参考页，收录 2 个组件、3 组动画和 54 条 Token，区分上游观察、图解、还原、页面补充与无障碍覆盖。
- 记录上游快速往返测试三次中的一次失败与独立暂停命中实验。加入纯 HTML/CSS 中文独立示例和实测截图。
- 同步跨项目选择、索引、Skill、哈希与参数验证。保留旧 ID 和原四个应用的验证状态。上游 MIT 范围不包含第三方视频片段。

## 2026-11-16 — v0.3 配套 Skill

- 新增design-knowledge-base Skill与UI元数据，支持自动匹配和显式调用。
- 提供只读定位、平台/项目/类型检索、稳定ID解析和Token过滤；保留来源、许可与验证状态。
- 本机配置与公开技能分开，显式无效路径不悄悄回退，目录迁移可重新绑定。
- 增加Skill行为测试与全局导航，保留已有项目资料及资源ID。

## 2026-11-16 — v0.2 DroidDeck

- 新增DroidDeck 0.7.1 / f65e7a3d436b独立资料：7个组件、9个动画，保留GPL-3.0及不可直接迁移的运行时边界。
- 覆盖焦点多边积分、ChipGlide、LaunchFlood、PageFlood、LiftHero、按钮、RGB主题、Canvas Logo与Activity XML交接。
- 新增3组adapted示例；单边弹簧模型通过Node行为验证，2份Compose控制器未编译/未运行。
- 动态项目导航、四项目对比、候选扫描、参数证据、索引和BACKLOG同步更新。原项目源码保持不变，不上传运行时/游戏图像/密钥。
- 保留v0.1既有项目与资源ID。

## 2026-11-16 — v0.1 核心系统与高价值动画

- 首次建立三个独立项目资料，固定main Commit，保留来源哈希和完整上游许可证。
- 提取13个组件、19个动画、929条Token声明/分析记录（主题条目分别计数，非929个独立语义角色）。
- 建立7组adapted示例，其中2个数值/生命周期内核经Node验证，无原项目运行或视觉验证。
- 全仓候选清单与逐项目BACKLOG区分扫描与深读；记录mobile Sidebar注释过时、局部圆角规则冲突、Desktop fade-scale命名与实现差异。
- 增加Schema、CATALOG、Agent调用协议、维护流程和可重复验证工具。
