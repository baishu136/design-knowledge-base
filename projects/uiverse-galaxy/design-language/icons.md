# icons

Galaxy 不依赖外部图标字体，图标分为三类：
1. **内联 `<svg>`（1,228 份，32.3%）**：通过 `currentColor` 随状态变色，常见于开关双态图标缩放互换（`Galahhad_modern-quail-75.html` 的 `.cross` / `.checkmark`）。
2. **SVG 路径描边变形（102 份）**：用 `stroke-dasharray` + `stroke-dashoffset` 逐笔绘出对勾（`Shoh2008_perfect-mouse-3.html`），或用单条连续曲线 600ms 变形汉堡与叉号（`JulanDeAlb_tall-swan-6.html`）。
3. **纯 CSS 伪元素几何（1,499 份含 `::before`/`::after`）**：旋转三角箭头、斜切滑扫遮罩（`adamgiebl_pink-chicken-70.html`）与双块加载器。

**分析**：装饰性内联 SVG 迁移时须补 `aria-hidden="true"`，由外层按钮或 `<label>` 承担语义名称。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Toggle-switches/Galahhad_modern-quail-75.html:140` — `.switch input:checked+.slider .checkmark`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L140)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:91` — `.icon-checkbox path`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L91)
- [`Checkboxes/JulanDeAlb_tall-swan-6.html:46` — `SVG hamburger morph`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/JulanDeAlb_tall-swan-6.html#L46)
- [`Tooltips/Siyu1017_giant-catfish-51.html:46` — `pure transform tooltip + z-index 99999`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/Siyu1017_giant-catfish-51.html#L46)
- [`Buttons/adamgiebl_pink-chicken-70.html:50` — `.cssbuttons-io skew sweep`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/adamgiebl_pink-chicken-70.html#L50)
