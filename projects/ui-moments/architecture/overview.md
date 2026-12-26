# overview

四层零运行时依赖架构：
1. **原创源码层（`gallery/originals/`）**：6 份自包含演示页（36 款控件）+ `interaction.css`（33 行）+ `interaction.mjs`（129 行），静态服务直开。
2. **离线与影子节点编译层（`tools/build-standalone.mjs` / `build-original-cards.mjs`）**：按源码注释定界符抽取 3 款离线单文件 HTML，并将 36 款控件拆为 `cards-first`/`cards-wide`/`cards-later` 三批通过自定义元素 `<ui-original-card>` + Declarative Shadow DOM 直接首屏渲染，避开首屏多 iframe 开销。
3. **加载器参数化引擎（`gallery/loaders/`）**：18 款纯 CSS 加载器由 Shadow DOM 挂载，`shadowRoot.getAnimations()` 精准暂停/续播，编辑器支持实时调参与离线 HTML/JSX 导出。
4. **画廊调度层（`assets/gallery.mjs` / `catalog.mjs`）**：按玩法分类（`tap`/`drag`/`type`/`color`/`loading`/`other`），首批 24 卡，双层 `IntersectionObserver`（320px 预挂 + 入屏播），并发 iframe 上限 5。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`assets/embed.js:4` — `embed protocol init`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/embed.js#L4)
- [`assets/original-cards.mjs:101` — `ui-original-card element`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/original-cards.mjs#L101)
- [`assets/catalog.mjs:117` — `initialCardCount`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/catalog.mjs#L117)
- [`assets/gallery.mjs:51` — `concurrentFrameLimit`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.mjs#L51)
- [`tools/build-standalone.mjs:13` — `standalone targets`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/tools/build-standalone.mjs#L13)
- [`tools/build-original-cards.mjs:17` — `3 card batches`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/tools/build-original-cards.mjs#L17)
- [`gallery/loaders/preview.mjs:10` — `Shadow DOM play/pause`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/loaders/preview.mjs#L10)
- [`gallery/loaders/editor.mjs:17` — `parametric ranges`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/loaders/editor.mjs#L17)
