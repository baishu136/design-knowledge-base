# 多项目设计知识库

这是基于固定源码快照的设计与动效工程资产。每个项目独立保留规则；跨项目总结不会回写或混合原始Token。当前交付是**核心系统与高价值动画首轮建库**，不是全仓每一个页面/动画的逐项审计完成声明。

## 入口

**[预览引导清单](previews/README.md)** · [下载 ZIP](https://github.com/baishu136/design-knowledge-base/archive/refs/heads/main.zip) · [离线交互预览](previews/index.html) · [数字代号表](previews/codes.json)

先选项目，再点组件或动画名称进入演示文件。下表的“预览”可直接进入该项目的二级清单。下载仓库后打开 previews/index.html，可按四位代号反查，例如 4615。

**[打开组件演示总览](demos.html)** · 38 个组件 / 37 个独立 HTML 文件。下载或克隆仓库后，在本地双击根目录 demos.html，可搜索项目和组件。每个演示也可单独保存、离线打开。GitHub 文件页只展示源码。

在组件 README 中选「打开 HTML 演示」，或通过 CATALOG 的 example_paths 定位。界面数据均为本地模拟，浏览器测试不代表原生平台验收。[逐项测试记录](component-validation.json)

1. Agent先读 [CATALOG.json](CATALOG.json)，按平台、关键词和资源类型筛选。
2. 按 [AGENTS.md](AGENTS.md) 按需读取项目概述、组件或动画规格。
3. 人类可从下列项目导航进入；横向选择看 [对比](shared/comparisons/projects.md)。

| 项目 | 预览 | 分析版本 | 组件 | 动画 | 核心特征 |
|---|---|---|---:|---:|---|
| [cherry-studio-app](projects/cherry-studio-app/README.md) | [预览](previews/cherry-studio-app/README.md) | 0.5.5 / e6d157d2ea60 | 5 | 6 | 移动端中性优先、绿色动作强调、红色仅作品牌；移动自有Vercel/Geist Token，并不继续镜像桌面数值。CherryUI统一跨平台组件外壳，局部原生适配和可中断动效。 |
| [mihon](projects/mihon/README.md) | [预览](previews/mihon/README.md) | 0.21.3 / 4823ba69ca65 | 4 | 6 | 以书库与沉浸阅读为中心 |
| [cherry-studio](projects/cherry-studio/README.md) | [预览](previews/cherry-studio/README.md) | 2.2.2 / c3263227592a | 4 | 7 | 内容优先的多栏AI工作台 |
| [droiddeck](projects/droiddeck/README.md) | [预览](previews/droiddeck/README.md) | 0.7.1 / f65e7a3d436b | 7 | 9 | 面向触摸、鼠标与手柄焦点的游戏启动器 |
| [smooth-option-switcher](projects/smooth-option-switcher/README.md) | [预览](previews/smooth-option-switcher/README.md) | 1.0.0 / 190a9fca0dca | 2 | 3 | 双层互斥选项与常驻滑块 |
| [lilt](projects/lilt/README.md) | [预览](previews/lilt/README.md) | v0.2.0 / 3dbdc3fa3826 | 16 | 13 | 面向微控制器与桌面模拟器的 Go GUI 框架。以 128×64 为逻辑基准，位图字形、单个反色焦点框与可重定向的弹簧共同表达导航和操作结果。 |

[Smooth Option Switcher 浏览器记录](projects/smooth-option-switcher/references/browser-checks.md)包含参考页快速切换的已知问题。可直接打开[独立中文示例](projects/smooth-option-switcher/animations/primary-glide/examples/README.md)。其余四个应用及 [Lilt 框架](projects/lilt/README.md)尚未实机验证。Node 数值测试未测量视觉效果或设备性能。详见 [执行报告](EXECUTION-REPORT.md) 和 [验证报告](VALIDATION.md)。

## 资料层次与可信度

- 原始层：外部source-repositories的固定源码快照、完整许可证、每条资源的source-reference与SHA256。
- 规格层：设计语言、tokens.json、组件与动画spec.json；事实source-verified，意图解释标“分析”。
- 移植层：examples 标明 adapted 或 original-reimplementation、覆盖子集和差异；通过数值内核验证不等于视觉验证。

tokens.json保留CSS变量表达式及静态别名替换，不伪称浏览器computed style；Material依赖默认值没有追溯时保留未知。

## 维护

数据作者入口是tools/author.py；tools/build.py只写本知识库，绝不执行上游构建/安装。修改生成文档前先修改作者数据，避免下次重建覆盖手工改动。新增资源的来源与状态在结构化文件中保存。更新版本按 [维护流程](MAINTENANCE.md)。

DroidDeck、Smooth Option Switcher 和 Lilt 分别在 tools/author_droiddeck.py、tools/author_switcher.py 和 tools/author_lilt.py 维护，由 author.py 统一调用。各项目共享生成器，不共享原始设计规则。

```powershell
python design-knowledge-base/tools/author.py
node design-knowledge-base/tools/check-examples.mjs
node design-knowledge-base/tools/check-droiddeck.mjs
python design-knowledge-base/tools/publish.py
python design-knowledge-base/tools/validate.py
```

上述命令从本工作区根目录执行，或对脚本使用绝对路径。不得把acquire.py当作日常更新按钮：它下载新快照且不执行差异审查。

## 配套 Skill

[design-knowledge-base Skill](skills/design-knowledge-base/SKILL.md)提供按需定位、检索、ID解析和Token过滤。可将skills/design-knowledge-base整个目录复制到本机Codex技能目录，按Skill中的路径优先级绑定已有知识库。公开副本不包含本机config.local.json。

安装后可用 `$design-knowledge-base` 调用。例如：“使用 `$design-knowledge-base`，为Android项目查找可复用的焦点动画，读取规格、许可和验证范围后实现。”技能不会因为被调用而自动执行原项目或发布远端变更。
