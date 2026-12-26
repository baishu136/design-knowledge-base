# materials

- **合成隔离**：画廊卡片 `.ui-item` 声明 `contain: layout paint`，悬停提亮描边至 `--c-line-2` 并叠加轻投影（深色黑影 / 浅色冷靛偏色）。
- **审慎磨砂策略**：通用顶栏 `.top.scrolled` 使用 `backdrop-filter: blur(18px) saturate(1.5)`，但画廊页 `.gallery-page .top.scrolled` 显式关闭 `backdrop-filter: none`，源码注释直指原因：避免对滚动/运行中的实时动画预览反复背景模糊合成。
- **精细指针径向聚光边框（`.ui-card-light`）**：仅在 `(hover: hover) and (pointer: fine)` 且未开启减动时生效，通过 `padding: 1px` + `mask-composite: exclude` 仅在 1px 边框上渲染半径 100px 边缘高光。
- **原创控件层次**：用两层柔和 `--shadow` 与微弱径向内高光塑造触觉体积，避免厚重拟物纹理。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`assets/site.css:22` — `.top.scrolled glass`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L22)
- [`assets/gallery.css:4` — `gallery disable backdrop blur`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L4)
- [`assets/gallery.css:180` — `.ui-item containment`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L180)
- [`assets/gallery.css:194` — `.ui-item hover shadow`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L194)
- [`assets/gallery.css:229` — `.ui-card-light mask border`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L229)
- [`gallery/originals/index.html:40` — `originals light shadow`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L40)
- [`gallery/originals/index.html:59` — `originals dark shadow`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L59)
