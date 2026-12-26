# 恒速悬停溢出文字跑马灯与无障碍手动降级（9917）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9917) · 独立 Web 演示录制，动图经过采样和停帧。

[![恒速悬停溢出文字跑马灯与无障碍手动降级（9917）](../../../../previews/token-monitor/9917.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9917)

ID：`token-monitor.animation.hover-overflow-marquee` · source-verified · 原项目未运行

单行溢出会话名/路径静止时以右侧 24px 柔化渐变裁切；悬停 240ms 后按恒定 100 px/s 阅读速度线性左移至尾部并撤除渐隐遮罩，移出立即复位；减动下自动退化为可手动横向滚动，不滥用易残影的原生 title。

适用：高密度窄栏桌面小组件中的超长会话名、模型名与文件路径。

不适用：纯触屏移动设备（无悬停交互）或需要常规拖选复制的静态段落。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
