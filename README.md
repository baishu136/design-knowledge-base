# 多项目设计知识库

这是基于固定源码快照的设计与动效工程资产。每个项目独立保留规则；跨项目总结不会回写或混合原始Token。当前覆盖核心设计系统和选定的高价值动画。各项目保留未深入分析的候选清单。

## 入口

**[在线体验全部组件和动画](https://baishu136.github.io/design-knowledge-base/)** · [按项目看动图](previews/README.md) · [下载 ZIP](https://github.com/baishu136/design-knowledge-base/archive/refs/heads/main.zip) · [离线交互预览](previews/index.html) · [数字代号表](previews/codes.json)

**[本轮动画复核与新增演示](shared/comparisons/motion-review-20261214.md)** · [预测返回（2617）](https://baishu136.github.io/design-knowledge-base/previews/#2617) · [阶梯菜单（4620）](https://baishu136.github.io/design-knowledge-base/previews/#4620) · [焦点跳跃（6624）](https://baishu136.github.io/design-knowledge-base/previews/#6624)

**2026-12-29 iOS 位置驱动分页**　[封面透视（3801）](https://baishu136.github.io/design-knowledge-base/previews/#3801) · [摩天轮（3803）](https://baishu136.github.io/design-knowledge-base/previews/#3803) · [指示器（3302）](https://baishu136.github.io/design-knowledge-base/previews/#3302) · [分页选型](shared/comparisons/pager-transforms.md)

**2026-12-29 页面聚焦与文字标注**　[聚焦移位（1801）](https://baishu136.github.io/design-knowledge-base/previews/#1801) · [受阻提示（1802）](https://baishu136.github.io/design-knowledge-base/previews/#1802) · [手绘接力（2803）](https://baishu136.github.io/design-knowledge-base/previews/#2803) · [动效选型](shared/comparisons/guided-attention.md)

**2026-12-28 Flutter 侧滑对照**　[固定（8701）](https://baishu136.github.io/design-knowledge-base/previews/#8701) · [伸展（8702）](https://baishu136.github.io/design-knowledge-base/previews/#8702) · [整组（8703）](https://baishu136.github.io/design-knowledge-base/previews/#8703) · [抽屉（8704）](https://baishu136.github.io/design-knowledge-base/previews/#8704) · [半程比较](shared/comparisons/slide-actions.md)

**2026-12-28 原生移动动效**　[Android 液滴滑条（6701）](https://baishu136.github.io/design-knowledge-base/previews/#6701) · [iOS 分页扩色（7701）](https://baishu136.github.io/design-knowledge-base/previews/#7701) · [图文交替（7703）](https://baishu136.github.io/design-knowledge-base/previews/#7703) · [跨平台迁移](shared/comparisons/native-mobile-motion.md)

**2026-12-28 手势导航**　[吸附翻页（4701）](https://baishu136.github.io/design-knowledge-base/previews/#4701) · [边缘回拉（4702）](https://baishu136.github.io/design-knowledge-base/previews/#4702) · [指针锚定（5701）](https://baishu136.github.io/design-knowledge-base/previews/#5701) · [缩放复位（5702）](https://baishu136.github.io/design-knowledge-base/previews/#5702) · [选型说明](shared/comparisons/gesture-navigation.md)

**2026-12-28 新增三个 Web 动效库**　[通知展开（1701）](https://baishu136.github.io/design-knowledge-base/previews/#1701) · [进位滚动（2701）](https://baishu136.github.io/design-knowledge-base/previews/#2701) · [插入让位（3702）](https://baishu136.github.io/design-knowledge-base/previews/#3702) · [如何选用](shared/comparisons/web-motion-libraries.md)

**2026-12-26 新增五个项目**：[Uiverse Galaxy 3D 推按（7611）](https://baishu136.github.io/design-knowledge-base/previews/#7611) · [UI Moments 果冻定向拉伸（8615）](https://baishu136.github.io/design-knowledge-base/previews/#8615) · [Ghost Downloader 3 亚克力通知栈（9311）](https://baishu136.github.io/design-knowledge-base/previews/#9311) · [CyIME 键帽 Hermite 压弹微光（9811）](https://baishu136.github.io/design-knowledge-base/previews/#9811) · [Token Monitor 物理数字滚轮（9911）](https://baishu136.github.io/design-knowledge-base/previews/#9911)

点击下方动图即可在线操作。项目表中的“预览”在 GitHub 内展示动图与操作说明，“在线”进入项目交互目录。可按四位代号搜索，例如 [4615](https://baishu136.github.io/design-knowledge-base/previews/#4615)。

| [图片生成珠光（1612）](https://baishu136.github.io/design-knowledge-base/previews/#1612) | [沉浸阅读控制层（2615）](https://baishu136.github.io/design-knowledge-base/previews/#2615) | [焦点环追随（4613）](https://baishu136.github.io/design-knowledge-base/previews/#4613) |
|:---:|:---:|:---:|
| [![珠光扫过](previews/cherry-studio-app/1612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1612) | [![阅读工具栏进退](previews/mihon/2615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2615) | [![方向键切换焦点](previews/droiddeck/4613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4613) |

动图录自本库独立 Web 演示，经过采样和停帧。原生行为以各项目规格和验证范围为准。[录制记录](previews/recordings.json) · [交互测试](component-validation.json)

[逐个体验组件](https://baishu136.github.io/design-knowledge-base/demos.html) · 80 个组件 / 79 个独立 HTML 文件。下载 ZIP 并解压后，双击 previews/index.html 或 [demos.html](demos.html) 即可离线使用。

1. Agent先读 [CATALOG.json](CATALOG.json)，按平台、关键词和资源类型筛选。
2. 按 [AGENTS.md](AGENTS.md) 按需读取项目概述、组件或动画规格。
3. 人类可从下列项目导航进入；横向选择看 [对比](shared/comparisons/projects.md)。

| 项目 | 预览 | 分析版本 | 组件 | 动画 | 核心特征 |
|---|---|---|---:|---:|---|
| [cherry-studio-app](projects/cherry-studio-app/README.md) | [预览](previews/cherry-studio-app/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#cherry-studio-app) | 0.5.5 / e6d157d2ea60 | 5 | 10 | 移动端中性优先、绿色动作强调、红色仅作品牌；移动自有Vercel/Geist Token，并不继续镜像桌面数值。CherryUI统一跨平台组件外壳，局部原生适配和可中断动效。 |
| [mihon](projects/mihon/README.md) | [预览](previews/mihon/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#mihon) | 0.21.3 / 4823ba69ca65 | 4 | 10 | 以书库与沉浸阅读为中心 |
| [cherry-studio](projects/cherry-studio/README.md) | [预览](previews/cherry-studio/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#cherry-studio) | 2.2.2 / c3263227592a | 4 | 10 | 内容优先的多栏AI工作台 |
| [droiddeck](projects/droiddeck/README.md) | [预览](previews/droiddeck/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#droiddeck) | 0.7.1 / f65e7a3d436b | 7 | 14 | 面向触摸、鼠标与手柄焦点的游戏启动器 |
| [smooth-option-switcher](projects/smooth-option-switcher/README.md) | [预览](previews/smooth-option-switcher/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#smooth-option-switcher) | 1.0.0 / 190a9fca0dca | 2 | 3 | 双层互斥选项与常驻滑块 |
| [lilt](projects/lilt/README.md) | [预览](previews/lilt/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#lilt) | v0.2.0 / 3dbdc3fa3826 | 16 | 14 | 面向微控制器与桌面模拟器的 Go GUI 框架。以 128×64 为逻辑基准，位图字形、单个反色焦点框与可重定向的弹簧共同表达导航和操作结果。 |
| [uiverse-galaxy](projects/uiverse-galaxy/README.md) | [预览](previews/uiverse-galaxy/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#uiverse-galaxy) | archive-adbd2adde0a2 / adbd2adde0a2 | 6 | 23 | 社区开源纯声明式 UI 片段归档库 |
| [ui-moments](projects/ui-moments/README.md) | [预览](previews/ui-moments/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#ui-moments) | 0.1.0 / a82d4693aa96 | 6 | 13 | 无彩极简交互 UI 与动效图鉴 |
| [ghost-downloader-3](projects/ghost-downloader-3/README.md) | [预览](previews/ghost-downloader-3/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#ghost-downloader-3) | 4.7.1 / 17b7576163af | 6 | 6 | 面向多协议高速下载的跨平台 Fluent Design 桌面工作台 |
| [cyime](projects/cyime/README.md) | [预览](previews/cyime/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#cyime) | 1.16.13 / d989f28c0360 | 6 | 9 | 基于 Rime 引擎的 Android 多形态离线中文输入法 |
| [token-monitor](projects/token-monitor/README.md) | [预览](previews/token-monitor/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#token-monitor) | 0.114.0 / 3b2f86ce0143 | 6 | 12 | 本地优先多形态 AI Token 与成本监控桌面应用 |
| [sonner](projects/sonner/README.md) | [预览](previews/sonner/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#sonner) | 2.0.8 / 0d32cb4cdab9 | 1 | 2 | React 通知库，前景卡片保留完整消息，后排露出层数。悬停展开后可以逐条处理。 |
| [number-flow](projects/number-flow/README.md) | [预览](previews/number-flow/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#number-flow) | 0.6.2 / 41c1be83b218 | 1 | 2 | 分位滚动的数字显示组件，分别处理字形、符号和宽度。适合价格与统计读数。 |
| [auto-animate](projects/auto-animate/README.md) | [预览](previews/auto-animate/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#auto-animate) | 0.11.0 / cdaef5660220 | 1 | 3 | 监听父容器及直接子项的布局变化，自动选择移位、新增与删除轨道。适合动态表单和短列表。 |
| [embla-carousel](projects/embla-carousel/README.md) | [预览](previews/embla-carousel/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#embla-carousel) | 9.0.0-rc04 / c543bb7d557d | 1 | 2 | 无预设皮肤的轮播引擎。固定步长模拟与绘制插值分离，提供吸附导航与边缘回拉。分析的是 v9 候选版。 |
| [panzoom](projects/panzoom/README.md) | [预览](previews/panzoom/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#panzoom) | 4.6.2 / 1c8de6bc5d64 | 1 | 2 | 平移与缩放控制器。将滚轮、双指和按钮输入映射到统一的内容坐标系。 |
| [fluid-slider-android](projects/fluid-slider-android/README.md) | [预览](previews/fluid-slider-android/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#fluid-slider-android) | 0.3.1 / 20ff3c9bc3e7 | 1 | 2 | 数值标签在未操作时嵌入滑条。按住后浮起，液滴连接跟随手指移动，松开时回落。最低 API 16。 |
| [paper-onboarding](projects/paper-onboarding/README.md) | [预览](previews/paper-onboarding/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#paper-onboarding) | 6.1.5 / 6d11dda69156 | 1 | 3 | 由分页点发起的引导页换色。背景扩散、分页选中与内容交替分别计时。Podspec 声明 iOS 8.0、tvOS 9.0 起，未验证目标设备兼容性。 |
| [flutter-slidable](projects/flutter-slidable/README.md) | [预览](previews/flutter-slidable/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#flutter-slidable) | 5.3.0 / 1b4bb7a1f26e | 1 | 4 | 列表项两端的侧滑操作面板。相同滑动量可以驱动固定露出、伸展、整组平移或逐项抽屉。版本取自 master 的 pubspec，不代表应用商店发布状态。 |
| [driver-js](projects/driver-js/README.md) | [预览](previews/driver-js/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#driver-js) | 1.14.0 / 7c442ae7e272 | 1 | 2 | 在现有页面上移动聚焦区域，并用提示卡说明下一步。重点是目标几何、提示时机和受阻反馈。 |
| [rough-notation](projects/rough-notation/README.md) | [预览](previews/rough-notation/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#rough-notation) | 0.5.1 / 668ba82ac89c | 1 | 3 | 用手绘笔迹强调网页中的内容。按真实文本行宽和笔画长度分配时间，支持多目标顺序标注。 |
| [fs-pager-view](projects/fs-pager-view/README.md) | [预览](previews/fs-pager-view/README.md) · [在线](https://baishu136.github.io/design-knowledge-base/previews/#fs-pager-view) | 0.8.3 / f90ab7d2ee68 | 2 | 7 | iOS 图片分页与只读页码。以可见项中心相对视口的位置驱动九种变换，拖动时可回退到任意中间姿态。 |

分析版本列为设计系统基线。补充动画的实际提交见单项规格和各项目的[动画复核](shared/comparisons/motion-review-20261214.md)。

[Smooth Option Switcher 浏览器记录](projects/smooth-option-switcher/references/browser-checks.md)包含参考页快速切换的已知问题。可直接打开[独立中文示例](projects/smooth-option-switcher/animations/primary-glide/examples/README.md)。其余十个上游项目（含四个早期应用、[Lilt 框架](projects/lilt/README.md)、[Uiverse Galaxy](projects/uiverse-galaxy/README.md)、[UI Moments](projects/ui-moments/README.md)、[Ghost Downloader 3](projects/ghost-downloader-3/README.md)、[CyIME](projects/cyime/README.md) 与 [Token Monitor](projects/token-monitor/README.md)）均保持上游 `runtime_verified=false`，仅独立 Web HTML 演示通过浏览器交互核验。Node 数值测试未测量视觉效果或设备性能。详见 [执行报告](EXECUTION-REPORT.md) 和 [验证报告](VALIDATION.md)。

## 资料层次与可信度

- 原始层：外部source-repositories的固定源码快照、完整许可证、每条资源的source-reference与SHA256。
- 规格层：设计语言、tokens.json、组件与动画spec.json；事实source-verified，意图解释标“分析”。
- 移植层：examples 标明 adapted 或 original-reimplementation、覆盖子集和差异；通过数值内核验证不等于视觉验证。

tokens.json保留CSS变量表达式及静态别名替换，不伪称浏览器computed style；Material依赖默认值没有追溯时保留未知。

## 维护

数据作者入口是tools/author.py；tools/build.py只写本知识库，绝不执行上游构建/安装。修改生成文档前先修改作者数据，避免下次重建覆盖手工改动。新增资源的来源与状态在结构化文件中保存。更新版本按 [维护流程](MAINTENANCE.md)。

DroidDeck、Smooth Option Switcher、Lilt、Uiverse Galaxy、UI Moments、Ghost Downloader 3、CyIME 与 Token Monitor 分别在 `tools/author_droiddeck.py`、`tools/author_switcher.py`、`tools/author_lilt.py`、`tools/author_uiverse_galaxy.py`、`tools/author_ui_moments.py`、`tools/author_ghost_downloader.py`、`tools/author_cyime.py` 与 `tools/author_token_monitor.py` 维护，由 `author.py` 统一调用。各项目共享生成器，不共享原始设计规则。

```powershell
python design-knowledge-base/tools/author.py
node design-knowledge-base/tools/check-examples.mjs
node design-knowledge-base/tools/check-droiddeck.mjs
python design-knowledge-base/tools/publish.py
python design-knowledge-base/tools/validate.py
```

上述命令从本工作区根目录执行，或对脚本使用绝对路径。不得把acquire.py当作日常更新按钮：它下载新快照且不执行差异审查。

## 配套 Skill

**[守拙鼠标动效 · 在线试用](https://baishu136.github.io/design-knowledge-base/skills/cursor.html)** · [四段原版动图](skills/shouzhuo-cursor/README.md) · [Skill 入口](skills/shouzhuo-cursor/SKILL.md) · [版本和哈希](skills/shouzhuo-cursor.json)

用 `$shouzhuo-cursor` 为演示动画添加模拟鼠标。支持指向、点击、拖放与名牌跟随。保留原有落点和点击时间，鼠标与控件共用同一个时钟。离线打开 [预览页](skills/cursor.html) 可切换四段 GIF，在线版另有 Canvas 交互。上游作者为守拙Shouzhuo，按 [MIT](skills/shouzhuo-cursor/LICENSE) 收录，保留两份许可。此 Skill 单独统计。

[design-knowledge-base Skill](skills/design-knowledge-base/SKILL.md)提供按需定位、检索、ID解析和Token过滤。可将skills/design-knowledge-base整个目录复制到本机Codex技能目录，按Skill中的路径优先级绑定已有知识库。公开副本不包含本机config.local.json。

安装后可用 `$design-knowledge-base` 调用。例如：“使用 `$design-knowledge-base`，为Android项目查找可复用的焦点动画，读取规格、许可和验证范围后实现。”技能不会因为被调用而自动执行原项目或发布远端变更。
