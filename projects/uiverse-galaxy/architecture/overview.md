# overview

全部 3,802 份片段严格采用 `<author>_<slug>.html` 命名并在头部注释写明 `From Uiverse.io by <author> - Tags: ...`。纯 CSS 片段由一段 HTML 紧接 `<style>` 构成；Tailwind 片段（433 份）不含 `<style>`，依赖宿主 Tailwind 构建与 JIT 任意值支持。

**四大样式污染实证（不可直接粘贴到全局样式表）**：
- 高频通用类名（`.card`/`.button`/`.switch`/`.slider`/`.tooltip`/`.loader`）跨作品必然碰撞；
- **511 份**含顶层裸标签规则（如 `cssbuttons-io_evil-monkey-41.html` 的顶层 `button {`）；
- **3 份**含全局 `*` 与 `body` 重置（如 `coding-masala_polite-monkey-88.html`、`Nawsome_green-turkey-32.html`，后者还引用了未定义的孤儿变量 `var(--duration)`）；
- 含硬编码 `id` 的单选/复选片段多实例复用时会发生 `<label for>` 指向冲突。

**分析（推荐隔离方案）**：生产落地优先使用 Web Component + Shadow DOM、CSS Modules、Vue Scoped 或 CSS `@scope`，同时清理 `body`/`*`/裸标签规则，并以唯一 ID 生成器替代硬编码 `id`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Buttons/cssbuttons-io_evil-monkey-41.html:18` — `button (3D pushable root)`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L18)
- [`Radio-buttons/coding-masala_polite-monkey-88.html:34` — `global * and body reset`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Radio-buttons/coding-masala_polite-monkey-88.html#L34)
- [`Toggle-switches/Nawsome_green-turkey-32.html:111` — `global *, html, body pollution`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Nawsome_green-turkey-32.html#L111)
- [`Toggle-switches/Nawsome_green-turkey-32.html:37` — `undefined --duration variable`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Nawsome_green-turkey-32.html#L37)
- [`Checkboxes/gamerlord295_shaggy-mule-36.html:9` — `Tailwind peer-checked checkbox`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/gamerlord295_shaggy-mule-36.html#L9)
- [`Radio-buttons/Yaya12085_orange-eagle-19.html:72` — `:has(input:checked) slider`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Radio-buttons/Yaya12085_orange-eagle-19.html#L72)
