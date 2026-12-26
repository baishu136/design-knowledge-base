# 桌面弹出卡片滑入滑出与队列重排（9311）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9311) · 独立 Web 演示录制，动图经过采样和停帧。

[![桌面弹出卡片滑入滑出与队列重排（9311）](../../../../previews/ghost-downloader-3/9311.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9311)

ID：`ghost-downloader-3.animation.popup-slide-stack` · source-verified · 原项目未运行

新卡片自屏右外侧 333ms 减速滑入右下角，关闭 167ms 加速滑出，队列变动 250ms 垂直重排，右滑未满 1/3 宽度则平滑回弹。

适用：桌面右下角非抢焦通知与滑动清除卡片队列。

不适用：Wayland 环境或高频抖动微型提示。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `17b7576163af`。

[交互 HTML 演示](../../components/acrylic-popup-stack/examples/demo.html) · [范围与验证](../../components/acrylic-popup-stack/examples/example.json)
