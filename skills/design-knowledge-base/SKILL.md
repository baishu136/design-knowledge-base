---
name: design-knowledge-base
description: "按需检索本地设计知识库，学习和迁移 Cherry Studio Mobile、Mihon、Cherry Studio Desktop、DroidDeck、Smooth Option Switcher、Lilt（TinyGo / OLED）、Uiverse Galaxy、UI Moments、Ghost Downloader 3、CyIME 与 Token Monitor 的设计语言、组件、手势、焦点和动画实现。用于从已有源码分析中选方案、对比项目风格、提取主题 Token、按规格复用动效；一般 UI 任务仅在需要参考这套知识库时使用。"
---

# 设计知识库

从已有的固定源码分析中定位可用知识，再适配用户当前项目。知识库与技能分开存放；本技能不内置整份知识库，也不在检索时自动下载、安装依赖或执行原项目。

## 找到资料

使用技能目录内的 `scripts/kb.py`。命令均可从任意目录执行；下面的脚本路径相对**本技能目录**，实际执行时替换为已读到的绝对路径。

```text
python scripts/kb.py locate
python scripts/kb.py search "计费" --project smooth-option-switcher --platform Web --type animation
python scripts/kb.py search focus --project droiddeck --type animation --limit 4
python scripts/kb.py resolve droiddeck.animation.focus-glide
python scripts/kb.py search 焦点 --project lilt --platform TinyGo --type animation
python scripts/kb.py resolve lilt.animation.cursor-glide
python scripts/kb.py resolve 4615
python scripts/kb.py resolve 8615
python scripts/kb.py resolve 9911
python scripts/kb.py search 玻璃 --project cyime --platform Android --type component
python scripts/kb.py tokens --project cherry-studio-app --name primary --theme dark --limit 6
```

定位优先级：`--kb-root` → 环境变量 `DESIGN_KNOWLEDGE_BASE` → 本技能的 `config.local.json` 中 `kb_root` → 技能所在知识库 → 当前目录及父目录中的知识库。显式路径失效时报告错误，不悄悄换库。

本机安装可使用 `config.local.json` 绑定位置；它属于本机配置，不写进公开仓库。移动知识库后更新该配置，或传 `--kb-root`。无匹配时先减少关键词或取消平台过滤，必要时看项目 BACKLOG 与候选清单；不要凭空补出资源。

## 按需阅读与实现

1. 从 `locate` 返回的 `AGENTS.md` 了解资料约定。用 `search` 筛选平台、项目、类型；不要加载整个索引、Token 表和候选源码清单。查询用少量关键词或稳定资源 ID，例如 `focus`、`sheet`、`menu`、`reader`、`shader`。
2. 对选定 ID 或四位数字代号用 `resolve` 获得绝对路径。比如 `4615` 或 `（4615）` 可定位启动场景扩张，返回的 `preview_path` 指向可离线操作的 HTML。按项目浏览可打开知识库的 `previews/index.html`。先读项目 `manifest.json`、`design-language/overview.md`，再读目标资源的 README 与 `spec.json`。遇到配色需求，用 `tokens` 只取相关角色。
3. 从 `example_paths` 定位示例，并读同目录 `example.json`，确认它实际覆盖的子集、依赖、差异和验证范围。没有示例时可按行为规格实现，不声称原库提供了完整移植代码。
4. 对关键参数和边界回溯 `sources` 的固定 Commit 链接或本地快照。`source-map.json` 用于查哈希；`animation-discovery.json` 只是词法候选，不等于确认过的动画。
5. 根据当前框架重建输入、状态、轨道、中断、退出保留、焦点与手势竞争；保留用户项目架构。主题值与动效参数始终归属于原项目，不将不同项目的数值混成某个项目的官方规范。
6. 引用或改编前读项目 `LICENSE-NOTES.md`。Cherry 两项目标 AGPL-3.0，Mihon 标 Apache-2.0，DroidDeck、Ghost Downloader 3 与 CyIME 标 GPL-3.0（CyIME 另严禁复用 Xime/CyIME 商标、包名与非商用模型）。Lilt、Uiverse Galaxy（建议同步署名原社区作者）、UI Moments 原创核心（排除 Geist OFL-1.1 与 Astryx/Fluent 第三方示例）与 Token Monitor 桌面主体（排除第三方厂商标志、Basil CC-BY-4.0 与官网 `site/` Commons Clause 光效资产）标 MIT。Smooth Option Switcher 的 MIT 限上游原创贡献，视频还原片段单独保留权利。以目标资源和上游文件为准。保留必要来源、署名和修改说明。

## 选择线索

- 触摸菜单的测量、反向触发与退出保留：`cherry-studio-app.animation.menu-panel`。
- 沉浸阅读控制层：`mihon.animation.reader-bars`；长书库滚动反馈：`mihon.animation.fast-scroller`。
- 桌面可调整资源栏：`cherry-studio.component.resource-pane` + `cherry-studio.animation.resource-pane`；模态焦点与退出：`cherry-studio.animation.dialog`。
- 小屏方向键导航可从 `lilt.animation.cursor-glide`、`lilt.animation.scroll-wave` 和 `lilt.component.list` 进入。区分指数跟随和弹簧，Response 不能直接当作持续时长。HTML 验证只覆盖 Web 演示。
- 手柄焦点、多边弹簧和场景交接：`droiddeck.animation.focus-glide`、`droiddeck.animation.launch-flood`、`droiddeck.animation.lift-sheet`。
- Web 方案和月付/年付选择可从 `smooth-option-switcher.component.plan-switcher` 进入。读 `smooth-option-switcher.animation.submenu-expand` 和 `smooth-option-switcher.reference.browser-checks`，检查收起中旧标签误命中。可运行的独立示例为 `smooth-option-switcher.example.nested-selector`。
- 纯 CSS 零脚本微交互范式：`uiverse-galaxy.component.pushable-3d-button`（`7101`）、`uiverse-galaxy.animation.wave-label-underline-reveal`（`7613`）；迁移须做样式隔离、键盘可聚焦改造与减动补齐。
- 无彩极简触觉控件与零依赖解析阻尼弹簧：`ui-moments.animation.jelly-directional-stretch`（`8615`）、`ui-moments.component.detent-dial`（`8102`）、`ui-moments.animation.swipe-velocity-confirm`（`8616`）；生产需移除画廊自动复位定时器。
- 桌面 Fluent 高密度下载卡片、不抢焦亚克力通知栈与分段进度补间：`ghost-downloader-3.component.acrylic-popup-stack`（`9103`）、`ghost-downloader-3.animation.segmented-progress-easing`（`9312`）；外部 `qfluentwidgets` 委托参数保持 `null`，桌面主线不与 `android/` 子工程混写 Token。
- Android 多形态离线输入法、AGSL 液态玻璃键帽、Hermite 压弹微光与键缝光网：`cyime.component.tri-state-floating-keyboard-container`（`9501`）、`cyime.animation.keycap-hermite-press-glow`（`9811`）、`cyime.animation.key-gap-light-network-pulse`（`9812`）；注意 API 33+ AGSL 降级与商标/模型边界。
- 零框架多形态 AI 用量监控桌面台、贴边凹弧停靠轨、灵动刘海、四通道物理滚轮与拓扑波导光束：`token-monitor.component.edge-dock-rail-and-card`（`9601`）、`token-monitor.component.macos-notch-panel`（`9602`）、`token-monitor.animation.numeric-glyph-roll`（`9911`）、`token-monitor.animation.topology-waveguide-pulse`（`9915`）；注意原生桥接、厂商标志与官网 Commons Clause 资产边界。
- 跨项目选择：读取 `shared/comparisons/projects.md`，再回到各自规格，避免把比较结论当官方 Token。

这些 ID 是导航线索；实际可用项目和覆盖范围以当前索引为准。

## 证据与交付

- `null` 是未确认参数，不能补成 0 或凭印象填框架默认值。`inferred` 是分析推断，不是作者声明。
- `source-verified` 只证明读过源码。`runtime-verified` 必须连同 `runtime_scope` 阅读；Node 数值内核通过不等于 Compose/RN/DOM 视觉或设备验证。Web 参考页的 Chromium 记录包含一次连点失败。上游视频来源分级见 Token 的 video_provenance，仓库的还原参数不能当作视频原作者提供的参数。
- Token 的 `value` 可能是 CSS 引用或公式；`resolved_expression` / `effective_theme_expressions` 也不是浏览器实测 computed style。DroidDeck 等项目的命名预设不能统一强套 light/dark。
- 实现后按实际范围检查快速重触发、取消、卸载、焦点恢复、Reduce Motion、低性能设备；缺少运行条件时明确未验证，不填写虚构 FPS。
- 交付说明所用资源 ID、固定版本来源、迁移差异、许可证与实际验证范围。用户只要查阅时直接答复资料；用户要开发时继续完成其授权的实现。

用户要求新增或更新知识库时，按根目录 `MAINTENANCE.md` 更新作者数据、来源、规格、索引和变更记录，保留旧资源 ID。检索或使用本技能本身不额外授权修改原始源码、发布远端变更或安装软件。
