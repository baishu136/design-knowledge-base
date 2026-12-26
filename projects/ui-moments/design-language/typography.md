# typography

站点捆绑 Vercel 可变字体 `Geist`（`100–900`）与 `Geist Mono`（`100–900`，均属 SIL OFL 1.1），设置 `font-display: swap`、`font-synthesis: none`；中文交由 `PingFang SC` / `HarmonyOS Sans SC` / `Microsoft YaHei` / `Noto Sans SC` 系统链承接。

画廊 Hero 标题 `clamp(28px, 3.6vw, 48px)` / `font-weight: 620` / `line-height: 1.12`，英文紧字距 `-.045em`，`:root:lang(zh-CN)` 特化放宽至 `-.01em` 防汉字拥挤。卡片标题 `14px/630`，等宽元信息/快捷键 `11px var(--f-mono)`。全部动态数字（旋钮、滚轮、点赞计数、评分、方案价格）强制 `font-variant-numeric: tabular-nums` 防止数值变化引起横向抖动。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`assets/site.css:3` — `@font-face Geist`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L3)
- [`assets/site.css:4` — `@font-face Geist Mono`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L4)
- [`assets/site.css:10` — `--f-sans`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L10)
- [`assets/site.css:11` — `--f-mono`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L11)
- [`assets/gallery.css:16` — `hero h1 tracking`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.css#L16)
