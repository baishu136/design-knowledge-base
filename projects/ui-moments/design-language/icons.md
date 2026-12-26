# icons

外壳与 36 款原创控件零外部图标库，全部手写极简线框内联 SVG（`fill: none; stroke: currentColor; stroke-linecap: round; stroke-linejoin: round`）。品牌标志为 `2×2` 圆角方格网格（`assets/icon.svg`）；画廊卡片展开图标用 `13×13px` Data-URI SVG `mask` 着色避免重复挂 SVG DOM；多个原创控件采用 `stroke-dasharray` / `stroke-dashoffset` 实现笔画自绘（如长按确认对勾 24）。第三方图标库仅用于 `gallery/astryx/`，不属原创体系。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`assets/icon.svg:1` — `favicon 2x2 grid mark`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/icon.svg#L1)
- [`assets/site.mjs:63` — `startViewTransition`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.mjs#L63)
- [`gallery/originals/index.html:229` — `hold check stroke`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L229)
