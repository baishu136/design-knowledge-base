# TaskCard 任务卡片与虚拟多选列表（9101）

`ghost-downloader-3.component.task-card` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9101) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

下载工作台核心列表行，在定高 60px 内承载进度、指标、多态按钮、分热区点击、框选批量操作与拖出文件。

## 结构

TaskCard(CardWidget) 水平排布多选框(23×23)、系统文件图标(48×48)、双行信息列、由 ButtonSpec 动态派生的右侧按钮组（含内嵌 16px 进度环 ChecksumButton）与绝对贴底 4px 进度条；宿主 TaskPage 维护上下 5 条缓冲的手工虚拟视口与底部悬浮 CommandBar。

## 参数

ROW_HEIGHT 60px、ROW_SPACING 8px、VIEWPORT_BUFFER 5；选中 2px themeColor 描边；校验环 16px/线宽 2px、停止方块 6×6px；每秒刷新一次。

## 交互状态

悬停按文本测宽区分热区（点已完成文件名打开文件、点信息行开抽屉、点空白选中）；支持 Shift+Click 范围选、Ctrl/Shift+Drag 框选与拖出已完成文件；按钮随运行/暂停/完成/校验态自动切换。

## 输入、输出与状态

输入 Task 与服务实例；子类借 infoFields/buttons/_createProgressBar() 声明式扩展协议能力；发射 selectionChanged 与 dragRequested。

## 反馈与生命周期

非活跃任务自动短路跳过重绘；虚拟滚动卸载卡片前先清子焦点防滚跳，且在嵌套弹窗事件循环期间延迟 deleteLater()。

## 框架无关迁移

用声明式元数据表替代硬编码布局；虚拟列表回收行前务必清焦点；按文字实际宽度区分内容点击与行选择。

## 最小用法（说明性片段，未编译）

```
class HttpTaskCard(TaskCard): buttons = [...]; def _createProgressBar(self): return SegmentedProgressBar(step, self)
```

## 限制

行高动态多行折行卡片或纯触屏小屏（按钮密集且依赖悬停与右键菜单）。

## 源码

- [`app/view/cards/task_cards.py:153` — `TaskCard.ROW_HEIGHT`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/cards/task_cards.py#L153)
- [`app/view/cards/task_cards.py:98` — `ChecksumButton.RING_SIZE`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/cards/task_cards.py#L98)
- [`app/view/cards/task_cards.py:552` — `TaskCard selected pen`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/cards/task_cards.py#L552)
- [`app/view/pages/task_page.py:130` — `TaskPage.VIEWPORT_BUFFER`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/pages/task_page.py#L130)
- [`app/view/components/band_selector.py:34` — `BandSelector timer`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/band_selector.py#L34)
