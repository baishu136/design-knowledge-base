# 自更新浮窗底部进度线平滑填充（9316）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9316) · 独立 Web 演示录制，动图经过采样和停帧。

[![自更新浮窗底部进度线平滑填充（9316）](../../../../previews/ghost-downloader-3/9316.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9316)

ID：`ghost-downloader-3.animation.progress-toast-fill` · source-verified · 原项目未运行

右下角 InfoBar 浮窗沿 6px 圆角底边以 16ms 指数逼近（系数 0.25）平滑绘制 3px 语义色进度线（下载琥珀→就绪绿→失败红）。

适用：应用自更新、后台导出等非阻塞底部进度提示条。

不适用：多条并发进度通知列表。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `17b7576163af`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
