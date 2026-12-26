# typography

全仓仅 641 份（16.9%）声明了 `font-family`，其余依赖宿主字体继承或 `font-family: inherit`。按钮与展示卡片偏爱 `16px–18px`（`1rem`–`1.1rem`）、中粗到超粗字重（`500`–`900`），高频结合 `letter-spacing`（455 份，如 `0.05em`）与 `text-transform: uppercase`（380 份）。

浮动标签输入框存在两种缩放路径：`AbanoubMagdy1_afraid-yak-99.html` 直接插值 `font-size: 18px -> 14px`，而 `alexruix_slippery-snail-18.html` 使用 `transform: translateY(-50%) scale(0.8)` 避免字号重排。

**分析**：Tooltip 等提示高频使用 `white-space: nowrap`，在中英文长文案与固定宽度结合时容易截断，迁移时须解除硬编码宽度并尽量用 `scale()` 替代 `font-size` 过渡。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Buttons/adamgiebl_pink-chicken-70.html:11` — `.cssbuttons-io letter-spacing`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/adamgiebl_pink-chicken-70.html#L11)
- [`Forms/alexruix_fat-cobra-72.html:68` — `dark login form card`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Forms/alexruix_fat-cobra-72.html#L68)
- [`Buttons/mayurd8862_bad-newt-60.html:14` — `neon multi-layer glow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/mayurd8862_bad-newt-60.html#L14)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:49` — `.wave-group floating label active`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L49)
- [`Inputs/alexruix_slippery-snail-18.html:18` — `Material floating label`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/alexruix_slippery-snail-18.html#L18)
