# 来源与复用边界

https://github.com/XiaoYouChR/Ghost-Downloader-3 @ `17b7576163af86ffad8d98210b7c6e95df344d3d`

上游 LICENSE 为 GNU General Public License version 3（Copyright (c) 2023-2026 XiaoYouChR），README_zh.md 同步声明 GPL v3.0 强传染性许可。摘录、改编须保留来源、修改说明及 GPL-3.0 许可，不可与本库 MIT/Apache/AGPL 标签混用。外部依赖分别适用其独立许可：PySide6/shiboken6（LGPL-3.0/GPL/商业）、XiaoYouChR/PyQt-Fluent-Widgets 软分叉（GPL-3.0）、pysidesix-frameless-window（LGPL-3.0）。另注：仓内 android/ 子工程另引入改造自 BiliTools（GPL-3.0）与 Kyant0/AndroidLiquidGlass（Apache-2.0）的组件及 Material Symbols（Apache-2.0），本轮仅分析桌面端且不分发任何上游源码、二进制或图标资产。

[补充版本与对应动画](references/motion-review.md)逐项区分基线与复核提交。

完整许可：[上游 LICENSE 原文](references/UPSTREAM-LICENSE.txt)。原始版权逐文件以固定版本源文件头及许可证为准；不替原作者授予商标、图标或第三方字体/图片权利。

- 原始源码：保存在知识库之外的 source-repositories，未改动。
- 分析文档与规格：本任务产出的总结；source-verified 与 inferred 按具体主张区分。
- adapted 示例：即使减少了业务依赖，仍保留来源和对应上游许可。
- original-reimplementation 示例：基于行为规格单独编写，明确与原框架/业务实现的差异。

未搬运上游截图、商标、字体与媒体；preview 内仅放独立 Web 研究示例。
