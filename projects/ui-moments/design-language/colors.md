# colors

源码存在**双默认极性**，迁移时切勿混淆：
- **站点画廊外壳（`assets/site.css`）**：默认深色（`#0b0b0c` 背景、`#161618` 舞台、`#fafafa` 主前景、`#c8c8cd`/`#96969d` 次弱文字、`9%`/`20%` 发丝线），通过 `:root[data-theme="light"]` 切换浅色（`#fafafa` 底、`#f2f2f3` 舞台、`#18181b` 前景）。
- **原创控件独立页（`gallery/originals/*.html`）**：`:root` 默认浅色（`--page:#fafafa`、`--surface:#f2f2f3`、`--raised:#fff`、`--ink:#18181b`），经 `:root[data-theme="dark"]` 切暗色，嵌入态由 `embed.js` 同步父页主题。

**单色语义映射**：`index.html`/`actions.html`/`inputs.html` 将 `--danger`、`--love`、`--ok`、`--warn` 映射为 `var(--ink)` 及其 `color-mix` 透明变体，以动效与图标而非红绿颜色区分语义。仅 `color.html` 引入暖光 `--glow`/`--sun`/`--moon` 及感知均匀 `oklch(.72 .15 var(--h))`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`assets/site.css:6` — `:root dark palette`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L6)
- [`assets/site.css:7` — `:root dark text`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L7)
- [`assets/site.css:8` — `:root dark lines`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L8)
- [`assets/site.css:18` — `:root light palette`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L18)
- [`gallery/originals/index.html:46` — `originals dark palette`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L46)
- [`gallery/originals/color.html:116` — `color light hues`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/color.html#L116)
- [`gallery/originals/color.html:117` — `color dark hues`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/color.html#L117)
- [`gallery/originals/color.html:121` — `hue orbit oklch`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/color.html#L121)
