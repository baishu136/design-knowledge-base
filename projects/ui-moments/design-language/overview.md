# overview

UI Moments 采用“极简无彩画廊（Monochrome-first）+ 触觉微交互原语”设计哲学。除 `gallery/originals/color.html` 的 3 个色彩控件与部分加载器默认色外，站点外壳与 33 款原创控件均维持黑/白/中性灰单色层次，将注意力聚焦于物理阻尼、手势因果与微状态反馈。

核心双轨原则：
1. **克制而一致的物理底座**：全站原创控件共享解析阻尼弹簧（`springValue`，衰减率 15、角频率 13、0.48s 强制落位）与双曲渐近橡皮筋（`rubberBand`，系数 0.35），帧率无关且不会无限晃动。
2. **原生语义优先**：表单类控件直接渐进增强原生 `<input>`，其余控件配齐 `role`、`aria-*`、完整键盘导航、`inert` 收起保护与 `prefers-reduced-motion` 降级。

**分析**：复现时可保留其物理公式、状态机与容错手势模型，配色完全按宿主品牌语义重配；站内 Fluent UI 与 Meta Astryx 目录属第三方集成示例，不纳入本原创设计语言。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`gallery/originals/index.html:25` — `monochrome tokens`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L25)
- [`assets/site.css:6` — `:root dark palette`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L6)
- [`gallery/originals/interaction.mjs:11` — `springValue`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L11)
- [`CREDITS.md:5` — `original work attribution`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/CREDITS.md#L5)
- [`LICENSE:3` — `MIT License`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/LICENSE#L3)
