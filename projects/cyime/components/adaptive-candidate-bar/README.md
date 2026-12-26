# CandidateBar 自适应候选栏与可重排工具栏（9503）

`cyime.component.adaptive-candidate-bar` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9503) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

键盘顶栏统一承接空闲快捷工具栏/剪贴板预览，以及输入态候选词列表、拉动展开与长按拖选改局部。

## 结构

ScaledCandidateBar 调控密度 → 左取消槽 + 中弹性区（Idle 态 ReorderableToolbar / 输入态 PullToExpandCandidates 包裹高摩擦 LazyRow）+ 右展开/收起槽。

## 参数

基准高 44dp（大屏 1.25x，候选字 >22sp 等比撑高至最高 88dp）；工具栏最小槽 36dp、日常长按 2000ms 换位、边缘 24dp 每 30ms 滚 ±8px；双向拉动阈值默认 48dp（阻尼 0.5x）。

## 交互状态

Idle（工具栏/自动填充/验证码）、Composing、AssociationOnly、候选页展开态、长句局部拖选态、工具栏拖动排序态。

## 输入、输出与状态

输入 state/page/candidatePageExpanded/toolbarActions/visuals/callbacks；工具栏排序通过 onReorder 映射回全量偏好表。

## 反馈与生命周期

状态切换采用 0.7→1.0 单层高位淡入（120ms）不吞连点；玻璃态自动加厚底条并叠 GlassTextHalo 达标 4.5:1。

## 框架无关迁移

候选栏切态不做双层交叉淡出防吞点击；用自绘位移橡皮筋且按下暂停回弹防点偏；工具栏可见序与全量配置序分离保留多布局专有槽。

## 最小用法（说明性片段，未编译）

```
ScaledCandidateBar(scale) { CandidateBar(state, visuals = visuals, callbacks = callbacks) }
```

## 限制

单行承载多段长文编辑（需切入独立覆盖面板）。

## 源码

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBar.kt:158` — `CandidateBarVisuals`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBar.kt#L158)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBarScale.kt:24` — `candidateBarScale`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBarScale.kt#L24)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidatePullGestures.kt:202` — `PullToExpandCandidates`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidatePullGestures.kt#L202)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/ReorderableToolbar.kt:190` — `TOOLBAR_REORDER_HOLD_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/ReorderableToolbar.kt#L190)
