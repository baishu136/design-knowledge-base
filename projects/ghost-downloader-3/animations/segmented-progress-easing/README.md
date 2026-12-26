# 多线程分块进度条指数平滑补间（9312）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9312) · 独立 Web 演示录制，动图经过采样和停帧。

[![多线程分块进度条指数平滑补间（9312）](../../../../previews/ghost-downloader-3/9312.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9312)

ID：`ghost-downloader-3.animation.segmented-progress-easing` · source-verified · 原项目未运行

将 1Hz 采样的离散多线程字节偏移按 16ms 指数逼近（系数 0.25）平滑生长为多段圆角胶囊，接壤区间自动融合。

适用：低频采样但需顺滑连续视觉反馈的多段并发进度条。

不适用：要求严格固定闭合时长或与刷新率无关匀速推进的时间轴（本实现固定 16ms 步进未按 dt 校正）。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `17b7576163af`。

[交互 HTML 演示](../../components/segmented-progress-bar/examples/demo.html) · [范围与验证](../../components/segmented-progress-bar/examples/example.json)
