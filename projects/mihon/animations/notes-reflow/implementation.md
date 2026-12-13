# 实现原理

setMarkdown 先于首帧门控。第一次只设置 contentUpdatedOnce，之后使用 snapTo(0) 与 animateTo(1)。animateContentSize 作用于 RichText，尺寸与透明度并行。分析上，只有新内容淡入，没有旧文与新文叠字。移植时保留父容器，由新排版决定目标高度。

## 生命周期与快速触发

相同内容键不重启。新内容取消上一个 LaunchedEffect，透明度再次从 0 起，尺寸跟新测量值。

## 框架无关行为

输入：LaunchedEffect(content) 的内容键变化

状态从 `{"first_alpha": 1, "update_alpha": 0}` 到 `{"alpha": 1, "size": "新内容测量值"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

保留 SelectionContainer，未见局部减动分支。建议减动时直达终值，不打断读屏焦点。

## 性能（静态分析，无 FPS 或内存实测）

改变高度会重新布局相邻项，解析 Markdown 也有开销。避免把每个流式字符当一轮完整更新。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/eu/kanade/presentation/manga/components/MangaNotesDisplay.kt:24` — `MangaNotesDisplay`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/app/src/main/java/eu/kanade/presentation/manga/components/MangaNotesDisplay.kt#L24)
- [`app/src/main/java/eu/kanade/presentation/manga/components/MangaNotesDisplay.kt:20` — `FADE_TIME`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/app/src/main/java/eu/kanade/presentation/manga/components/MangaNotesDisplay.kt#L20)
