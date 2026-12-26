# Ghost Downloader 3 · 交互预览

[全部项目](../README.md) · [在线体验](https://baishu136.github.io/design-knowledge-base/previews/#ghost-downloader-3) · [离线打开](../index.html#ghost-downloader-3) · [项目知识库](../../projects/ghost-downloader-3/README.md)

点击名称或动图即可在线操作。GIF 录自本库独立 Web 演示，经过采样和停帧，不能用于判断原生时长。右侧提供说明及本地文件。

## 组件

| 在线体验 | 如何操作 | 资料 |
|---|---|---|
| [TaskCard 任务卡片与虚拟多选列表（9101）](https://baishu136.github.io/design-knowledge-base/previews/#9101) | 点击不同区域体验分热区语义（点已完成文件名打开、点详情行看信息、点空白选中）；支持 Shift 范围选与校验进度环。 | [说明](../../projects/ghost-downloader-3/components/task-card/README.md) · [文件](../../projects/ghost-downloader-3/components/task-card/examples/demo.html) |
| [SegmentedProgressBar 多线程分段进度条（9102）](https://baishu136.github.io/design-knowledge-base/previews/#9102) | 点击推进分段下载或拆分新线程，观察 16 ms 指数趋近（0.25）平滑生长与相邻分块自动融合。 | [说明](../../projects/ghost-downloader-3/components/segmented-progress-bar/README.md) · [文件](../../projects/ghost-downloader-3/components/segmented-progress-bar/examples/demo.html) |
| [PopupStack 桌面亚克力堆叠弹窗（9103）](https://baishu136.github.io/design-knowledge-base/previews/#9103) | 推送通知或任务卡片观察 333 ms 滑入、250 ms 队列重排与 167 ms 滑出；可向右拖拽卡片超过 1/3 宽度关闭。 | [说明](../../projects/ghost-downloader-3/components/acrylic-popup-stack/README.md) · [文件](../../projects/ghost-downloader-3/components/acrylic-popup-stack/examples/demo.html) |
| [TaskDraftDialog 双模态任务草稿对话框（9104）](https://baishu136.github.io/design-knowledge-base/previews/#9104) | 在“主窗遮罩”与“独立置顶窗口”间热切换，保留已解析草稿；点击文件名可原位重命名（仅选主干不含扩展名）。 | [说明](../../projects/ghost-downloader-3/components/dual-mode-task-draft-dialog/README.md) · [文件](../../projects/ghost-downloader-3/components/dual-mode-task-draft-dialog/examples/demo.html) |
| [CollapsibleSettingCardGroup 设置组与联动目录（9105）](https://baishu136.github.io/design-knowledge-base/previews/#9105) | 点击组标题以 200 ms OutCubic 折叠展开，支持上移/下移调序、关键词跨组过滤与左侧目录锚点跳转。 | [说明](../../projects/ghost-downloader-3/components/collapsible-setting-group-nav/README.md) · [文件](../../projects/ghost-downloader-3/components/collapsible-setting-group-nav/examples/demo.html) |
| [RangeSlider 双柄视频裁剪滑块（9106）](https://baishu136.github.io/design-knowledge-base/previews/#9106) | 拖动两个手柄靠近观察气泡防碰撞避让；点击时间戳原位输入秒数；悬停轨道查看模拟帧预览。 | [说明](../../projects/ghost-downloader-3/components/range-trim-slider/README.md) · [文件](../../projects/ghost-downloader-3/components/range-trim-slider/examples/demo.html) |

## 动画

| 动图预览 | 在线体验与操作 | 资料 |
|---|---|---|
| [![桌面弹出卡片滑入滑出与队列重排（9311） 的独立 Web 演示](9311.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9311) | [桌面弹出卡片滑入滑出与队列重排（9311）](https://baishu136.github.io/design-knowledge-base/previews/#9311)<br>推送或右滑关闭弹窗，观察 333 ms 滑入、167 ms 滑出与 250 ms 队列重排。 | [说明](../../projects/ghost-downloader-3/animations/popup-slide-stack/README.md) · [文件](../../projects/ghost-downloader-3/components/acrylic-popup-stack/examples/demo.html) |
| [![多线程分块进度条指数平滑补间（9312） 的独立 Web 演示](9312.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9312) | [多线程分块进度条指数平滑补间（9312）](https://baishu136.github.io/design-knowledge-base/previews/#9312)<br>点击推进或拆分分块，观察 16 ms 指数趋近（0.25）平滑生长与相邻段自动融合。 | [说明](../../projects/ghost-downloader-3/animations/segmented-progress-easing/README.md) · [文件](../../projects/ghost-downloader-3/components/segmented-progress-bar/examples/demo.html) |
| [![安装按钮内嵌双相伸缩旋转环（9313） 的独立 Web 演示](9313.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9313) | [安装按钮内嵌双相伸缩旋转环（9313）](https://baishu136.github.io/design-knowledge-base/previews/#9313)<br>点击切换“空闲 → 不确定双相伸缩旋转环（2000 ms）→ 确定进度扇弧 → 空闲”，观察按钮锁宽且内置 6 px 停止方块。 | [说明](../../projects/ghost-downloader-3/animations/install-button-spinner/README.md) · [文件](../../projects/ghost-downloader-3/animations/install-button-spinner/preview/demo.html) |
| [![设置卡片组高度展开与收起（9314） 的独立 Web 演示](9314.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9314) | [设置卡片组高度展开与收起（9314）](https://baishu136.github.io/design-knowledge-base/previews/#9314)<br>点击分组标题或输入检索词，观察 200 ms OutCubic 折叠展开与目录联动。 | [说明](../../projects/ghost-downloader-3/animations/setting-group-collapse/README.md) · [文件](../../projects/ghost-downloader-3/components/collapsible-setting-group-nav/examples/demo.html) |
| [![可编辑文件名悬停下划线滑展（9315） 的独立 Web 演示](9315.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9315) | [可编辑文件名悬停下划线滑展（9315）](https://baishu136.github.io/design-knowledge-base/previews/#9315)<br>悬停或聚焦文件名，观察基线下 2 px 处 150 ms OutCubic 左至右滑展 1 px 下划线；点击可进入编辑并清除下划线。 | [说明](../../projects/ghost-downloader-3/animations/editable-label-underline/README.md) · [文件](../../projects/ghost-downloader-3/animations/editable-label-underline/preview/demo.html) |
| [![自更新浮窗底部进度线平滑填充（9316） 的独立 Web 演示](9316.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9316) | [自更新浮窗底部进度线平滑填充（9316）](https://baishu136.github.io/design-knowledge-base/previews/#9316)<br>推进更新下载进度或切换就绪/失败，观察 6 px 圆角底边 3 px 语义色进度线按 16 ms / 0.25 系数平滑补间。 | [说明](../../projects/ghost-downloader-3/animations/progress-toast-fill/README.md) · [文件](../../projects/ghost-downloader-3/animations/progress-toast-fill/preview/demo.html) |
