# overview

Galaxy 零 JS 运行时，沉淀了四类纯 CSS 状态机：
1. **指针/焦点伪类机**：`:hover`（1,829）、`:active`（597）、`:focus`（460）、`:focus-visible`（39）。
2. **Checkbox/Radio 兄弟组合器（`:checked +` / `~`）**：539 份作品以原生表单元素保存布尔/枚举状态，Tailwind 对应 `peer-checked:`（152 份）。
3. **现代父选择 `:has(input:checked)`**：40 份作品（如 `Yaya12085_orange-eagle-19.html`）免除了 input 必须外置的 DOM 限制。
4. **表单校验伪类 `:focus` + `:valid`**：驱动浮动标签常驻顶部，但强绑定 `required`。

**无障碍审计实证（迁移必补项）**：
- ≥311 份用 `display: none` / `hidden` 隐藏原生 `<input>` 导致键盘不可达，仅 34 份（0.89%）正确采用 `.visuallyhidden`（如 `Shoh2008_perfect-mouse-3.html`）；
- 528 份清空 `outline: none`，仅 39 份（1.03%）提供 `:focus-visible`（典范：`cssbuttons-io_evil-monkey-41.html`、`Allyhere_strong-pug-22.html`、`njesenberger_brave-firefox-90.html`）；
- 全仓仅 7 份（0.18%）含 `prefers-reduced-motion`（正面典范 `Allyhere_strong-pug-22.html`，反面空壳 `VashonG_spicy-crab-68.html`），仅 2 份含 `@media (hover: hover)`；纯 `:hover` 的翻转卡与 Tooltip 在键盘与触屏下不可达，生产须补 `:focus-within` / 按钮切换与 `aria-describedby`。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Toggle-switches/njesenberger_brave-firefox-90.html:95` — `@media (hover: hover) + focus-visible`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/njesenberger_brave-firefox-90.html#L95)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:29` — `.visuallyhidden`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L29)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:110` — `:focus ring`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L110)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:95` — `button:focus:not(:focus-visible)`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L95)
- [`Buttons/Allyhere_strong-pug-22.html:37` — `.btn-donate reduced motion`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/Allyhere_strong-pug-22.html#L37)
- [`Buttons/Allyhere_strong-pug-22.html:32` — `.btn-donate focus ring`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/Allyhere_strong-pug-22.html#L32)
- [`loaders/VashonG_spicy-crab-68.html:21` — `empty reduced-motion media block`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/VashonG_spicy-crab-68.html#L21)
- [`Radio-buttons/Yaya12085_orange-eagle-19.html:72` — `:has(input:checked) slider`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Radio-buttons/Yaya12085_orange-eagle-19.html#L72)
