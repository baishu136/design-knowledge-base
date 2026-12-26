# spacing

外壳容器 `--container: 1440px`、`--gutter: clamp(16px,5vw,76px)`、`--nav-h: 60px`（`<=560px` 降至 `52px`），画廊卡片间隙 `clamp(12px, 1.3vw, 20px)`。圆角四级：`--r-sm: 10px`、`--r-md: 16px`、`--r-lg: 24px`、`--r-pill: 999px`。

**容器查询自适应刻度**：原创舞台 `.stage` 声明 `container-type: size; height: 220px`，`.widget` 经 5 档 `@container` 自动在 `0.66–1.35` 倍率缩放；所有拖拽脚本均以 `rect.width / offsetWidth` 换算缩放系数，确保微缩卡片或放大详情中指针位移 1:1 跟手。触控设备（`pointer: coarse`）与小屏工具栏强制 `min-height: 44px`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`assets/site.css:12` — `layout tokens`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L12)
- [`assets/site.css:13` — `radius tokens`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L13)
- [`assets/gallery.css:150` — `grid card gap`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L150)
- [`gallery/originals/index.html:98` — `stage container query`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L98)
- [`gallery/originals/index.html:110` — `widget scale breakpoints`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L110)
- [`assets/gallery.css:469` — `coarse pointer target`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L469)
