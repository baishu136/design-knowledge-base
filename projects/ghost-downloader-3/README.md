# ghost-downloader-3

面向多协议高速下载的跨平台 Fluent Design 桌面工作台：高密度 60px 任务行、系统强调色与三端原生材质适配（Win11 Mica/Acrylic、macOS NSVisualEffectView、Linux KWin 阴影）、不抢焦右下角亚克力弹出栈与插件化 FeaturePack 架构。仓内另含独立 Android Compose 子工程（仅共享 Python 下载内核，不混写进桌面 Token）。

分析版本：4.7.1 / main / `17b7576163af86ffad8d98210b7c6e95df344d3d`。759 个文本源文件参与全仓候选扫描；226 条词法命中不等于 226 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#ghost-downloader-3) · [本项目预览清单](../../previews/ghost-downloader-3/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [TaskCard 任务卡片与虚拟多选列表（9101）](components/task-card/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9101) · [HTML 演示](components/task-card/examples/demo.html)
- [SegmentedProgressBar 多线程分段进度条（9102）](components/segmented-progress-bar/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9102) · [HTML 演示](components/segmented-progress-bar/examples/demo.html)
- [PopupStack 桌面亚克力堆叠弹窗（9103）](components/acrylic-popup-stack/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9103) · [HTML 演示](components/acrylic-popup-stack/examples/demo.html)
- [TaskDraftDialog 双模态任务草稿对话框（9104）](components/dual-mode-task-draft-dialog/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9104) · [HTML 演示](components/dual-mode-task-draft-dialog/examples/demo.html)
- [CollapsibleSettingCardGroup 设置组与联动目录（9105）](components/collapsible-setting-group-nav/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9105) · [HTML 演示](components/collapsible-setting-group-nav/examples/demo.html)
- [RangeSlider 双柄视频裁剪滑块（9106）](components/range-trim-slider/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9106) · [HTML 演示](components/range-trim-slider/examples/demo.html)

## 动画

- [桌面弹出卡片滑入滑出与队列重排（9311）](animations/popup-slide-stack/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9311) · [HTML 演示](components/acrylic-popup-stack/examples/demo.html)
- [多线程分块进度条指数平滑补间（9312）](animations/segmented-progress-easing/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9312) · [HTML 演示](components/segmented-progress-bar/examples/demo.html)
- [安装按钮内嵌双相伸缩旋转环（9313）](animations/install-button-spinner/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9313) · [HTML 演示](animations/install-button-spinner/preview/demo.html)
- [设置卡片组高度展开与收起（9314）](animations/setting-group-collapse/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9314) · [HTML 演示](components/collapsible-setting-group-nav/examples/demo.html)
- [可编辑文件名悬停下划线滑展（9315）](animations/editable-label-underline/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9315) · [HTML 演示](animations/editable-label-underline/preview/demo.html)
- [自更新浮窗底部进度线平滑填充（9316）](animations/progress-toast-fill/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9316) · [HTML 演示](animations/progress-toast-fill/preview/demo.html)

## 完成边界

主分析聚焦桌面端 PySide6 + Fluent Design 架构，覆盖 6 个高价值桌面组件与 6 组真实手写 Qt 动画/补间；凡委托给外部 pyside6-fluent-widgets 依赖的动画时长与曲线均严格标注为 null。android/ 独立原生客户端仅作架构定位与 BACKLOG 登记。原项目未安装依赖、未运行实机，全部为 source-verified 静态源码分析；HTML 演示为独立 Web 重写。
