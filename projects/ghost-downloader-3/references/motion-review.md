# ghost-downloader-3 动画复核 · 2026-12-26

基线 [`17b7576163af`](https://github.com/XiaoYouChR/Ghost-Downloader-3/tree/17b7576163af86ffad8d98210b7c6e95df344d3d) · 复核 main [`17b7576163af`](https://github.com/XiaoYouChR/Ghost-Downloader-3/tree/17b7576163af86ffad8d98210b7c6e95df344d3d)。首次建档即以固定提交按 Git 树校验全部 910 个文件；全部委托给外部 qfluentwidgets 依赖的参数保持 null。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [桌面弹出卡片滑入滑出与队列重排（9311）](../animations/popup-slide-stack/README.md) | `17b7576163af` | 相同 | 复现桌面右下角 333 ms 滑入、167 ms 滑出、250 ms 队列重排与右滑超 1/3 宽度关闭；Qt 亚克力/不抢焦属性仅在 Web 近似。 |
| [多线程分块进度条指数平滑补间（9312）](../animations/segmented-progress-easing/README.md) | `17b7576163af` | 相同 | 复现 16 ms 定时器与 FILL_EASING=0.25 指数趋近补间及相邻分块自动融合，不含真实多线程网络下载。 |
| [安装按钮内嵌双相伸缩旋转环（9313）](../animations/install-button-spinner/README.md) | `17b7576163af` | 相同 | 复现 2000 ms 双相伸缩旋转弧（450*t / 180*t 与 450+630*(t-1) / 180*(2-t)）及 16 px 环与 6 px 停止块几何。 |
| [设置卡片组高度展开与收起（9314）](../animations/setting-group-collapse/README.md) | `17b7576163af` | 相同 | 复现 200 ms OutCubic 折叠展开与目录联动；委托给外部 qfluentwidgets 的箭头旋转参数继续保持 null。 |
| [可编辑文件名悬停下划线滑展（9315）](../animations/editable-label-underline/README.md) | `17b7576163af` | 相同 | 复现 150 ms OutCubic 左至右 1 px 下划线（基线 +2 px），编辑态隐藏归零；独立 Web 演示近似 Qt QVariantAnimation。 |
| [自更新浮窗底部进度线平滑填充（9316）](../animations/progress-toast-fill/README.md) | `17b7576163af` | 相同 | 复现 16 ms / 0.25 指数趋近底边 3 px 进度线与三态语义色；外部 InfoBar 自身显隐时长保持 null。 |
