# TaskDraftDialog 双模态任务草稿对话框（9104）

`ghost-downloader-3.component.dual-mode-task-draft-dialog` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9104) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

统一承接新建、剪贴板、浏览器扩展与拖放链接的异步解析、行内重命名与批量确认，并支持遮罩模态与独立置顶浮窗无损热切换。

## 结构

MessageBoxBase 承载 700px 内容树（AutoSizingEdit + 进度条 + DraftCardGroup 每行 35px + OptionCardGroup），独立态外包 30px 标题栏 FramelessDialog 与自绘 PinButton。

## 参数

遮罩宽 700px（投影 60px、遮罩 rgba(0,0,0,76)）；解析防抖 1000ms；草稿行 35px（最少展示 5 行）；文件名 EditableLabel 悬停 150ms 下划线且编辑时仅预选主干不含扩展名。

## 交互状态

遮罩态/独立置顶态热切换不重建 DOM 与草稿；解析中显示不确定进度；单条失败展示红色原因与重试按钮；添加失败保留链接不清空。

## 输入、输出与状态

showMask()、showStandalone()、addUrls(urls)；确认后提交 TaskDraft 并记录最多 20 条历史目录。

## 反馈与生命周期

通过 removeWidget/setContent 在遮罩与独立壳间迁移同一内容树；独立态监听 LayoutRequest 自动夹紧屏幕可用高度。

## 框架无关迁移

将表单内容树与承载壳解耦以实现状态无损切换；文件名行内编辑自动排除扩展名选中区间并支持 Esc 取消。

## 最小用法（说明性片段，未编译）

```
dialog = TaskDraftDialog(draft, featureService, categoryService, mainWindow); dialog.showStandalone()
```

## 限制

macOS 外部唤醒不走独立无边框窗（先激活主窗再遮罩）；Wayland 隐藏置顶 PinButton。

## 源码

- [`app/view/dialogs/task_draft.py:162` — `TaskDraftDialog width`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_draft.py#L162)
- [`app/view/dialogs/task_draft.py:198` — `TaskDraftDialog parse debounce`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_draft.py#L198)
- [`app/view/dialogs/task_draft.py:32` — `PinButton`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_draft.py#L32)
- [`app/view/components/card_groups.py:58` — `DraftCardGroup.CARD_HEIGHT`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/card_groups.py#L58)
- [`app/view/cards/draft_cards.py:48` — `DraftCard.nameLabel`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/cards/draft_cards.py#L48)
