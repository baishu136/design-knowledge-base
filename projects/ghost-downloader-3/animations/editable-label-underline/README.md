# 可编辑文件名悬停下划线滑展（9315）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9315) · 独立 Web 演示录制，动图经过采样和停帧。

[![可编辑文件名悬停下划线滑展（9315）](../../../../previews/ghost-downloader-3/9315.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9315)

ID：`ghost-downloader-3.animation.editable-label-underline` · source-verified · 原项目未运行

静态呈纯净无框正文，鼠标移入 150ms OutCubic 在文字基线下 2px 处自左向右绘出 1px 下划线提示可点重命名，移出平滑收回。

适用：高密度草稿/列表中的静默行内重命名字段。

不适用：纯触屏界面或需无需悬停即显眼可输入的表单项。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `17b7576163af`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
