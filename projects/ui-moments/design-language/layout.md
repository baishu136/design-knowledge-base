# layout

画廊主栅格桌面 5 列（`--columns: 5`），`<=1080px` 折 3 列，`<=760px` 折 2 列且工具栏取消吸顶，`<=560px` 按钮缩为 `44×44px` 图标按钮。默认舞台宽高比 `1.55`，宽预览跨 2 列并由 `fillWideRows()` 自动补位孤立列防止行尾留白。

原创独立页采用 3/2/1 列响应式栅格；带 `#id` 切换单控居中，带 `?embed=ui` 隐藏外框使舞台撑满 `100dvh` 零圆角，供画廊内嵌复用。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`assets/gallery.css:151` — `.ui-grid 5-col`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L151)
- [`assets/gallery.css:246` — `.ui-stage aspect`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L246)
- [`assets/gallery.css:428` — `breakpoint 1080px`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L428)
- [`assets/gallery.css:440` — `breakpoint 560px`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L440)
- [`assets/embed.js:4` — `embed protocol init`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/embed.js#L4)
