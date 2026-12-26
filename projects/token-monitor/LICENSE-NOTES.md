# 来源与复用边界

https://github.com/Javis603/token-monitor @ `3b2f86ce0143827fde93683bbb5ed8d81727efe7`

主仓库根目录 LICENSE 为 MIT License（Copyright (c) 2026 Javis），worker/、leaderboard/ 与内置插件主体同样采用 MIT。须严格区分以下第三方与子项目边界：① plugins/model-intelligence/LICENSE 另含 Copyright (c) 2025 models.dev (catalog names and pricing)；② src/electron/renderer/icons/THIRD_PARTY_NOTICES.md 列出 Lucide（ISC/MIT）、Tabler/Octicons/T3 Code（MIT）及 Basil Icons 的 actions/zap.svg（CC-BY-4.0，复用须署名并说明改动）；③ 独立官网子项目 site/THIRD_PARTY_NOTICES.md 中的 hero-rays.webp / hero-rays-mobile.webp 采用 MIT + Commons Clause License Condition v1.0（禁止作为组件出售、再许可或移植分发），绝不可混入桌面 MIT 资产；④ assets/icons/ 与 vendorPresentation.js 收录 70+ 第三方 AI 厂商标志与配色，商标权归原权利人所有；⑤ 7 组 @font-face 仅通过 local() 引用本机字体，tokscale 二进制按需外部下载。本知识库不复制、不分发任何上游图标、图片或二进制文件。

[补充版本与对应动画](references/motion-review.md)逐项区分基线与复核提交。

完整许可：[上游 LICENSE 原文](references/UPSTREAM-LICENSE.txt)。原始版权逐文件以固定版本源文件头及许可证为准；不替原作者授予商标、图标或第三方字体/图片权利。

- 原始源码：保存在知识库之外的 source-repositories，未改动。
- 分析文档与规格：本任务产出的总结；source-verified 与 inferred 按具体主张区分。
- adapted 示例：即使减少了业务依赖，仍保留来源和对应上游许可。
- original-reimplementation 示例：基于行为规格单独编写，明确与原框架/业务实现的差异。

未搬运上游截图、商标、字体与媒体；preview 内仅放独立 Web 研究示例。
