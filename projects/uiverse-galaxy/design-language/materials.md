# materials

零图片、纯 CSS 材质是 Galaxy 最突出的工程资料价值，高频分为六类：
1. **三层立体键帽（3D Pushable）**：独立 `.shadow` + `.edge` + `.front`（`cssbuttons-io_evil-monkey-41.html`）。
2. **新拟态双外阴影（Neumorphism）**：`6px 6px 12px #c5c5c5, -6px -6px 12px #ffffff`（`adamgiebl_lucky-donkey-6.html`）。
3. **霓虹辉光（Neon Glow）**：多层同色内外 `box-shadow` 叠加（`mayurd8862_bad-newt-60.html`）。
4. **玻璃态（Glassmorphism）**：半透明表面 + `1px` 描边 + `backdrop-filter: blur(6px)`（全仓 117 份，代表 `SteveBloX_dangerous-warthog-85.html`）。
5. **镂空旋转渐变边框**：`conic-gradient` + `mask-composite: exclude` + `hue-rotate`（`Clenio21_stale-sloth-57.html`）。
6. **拟物渐变裁切与平铺图案**：`mask-image` 裁切金属拨杆（`njesenberger_brave-firefox-90.html`），以及 `Patterns/` 的 103 份零图片 `repeating-conic-gradient` 无缝纹理（`csemszepp_nasty-snake-68.html`）。

**分析**：高模糊半径 `backdrop-filter`、大面积 `mask-composite` 与持续 `hue-rotate` 在低端设备或多卡同屏时具有静态渲染成本风险，迁移前须限制实例数并测帧耗时。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Buttons/cssbuttons-io_evil-monkey-41.html:28` — `.shadow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L28)
- [`Buttons/adamgiebl_lucky-donkey-6.html:13` — `neumorphism dual shadow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/adamgiebl_lucky-donkey-6.html#L13)
- [`Buttons/mayurd8862_bad-newt-60.html:14` — `neon multi-layer glow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/mayurd8862_bad-newt-60.html#L14)
- [`Cards/SteveBloX_dangerous-warthog-85.html:13` — `glassmorphism card`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/SteveBloX_dangerous-warthog-85.html#L13)
- [`Cards/Clenio21_stale-sloth-57.html:47` — `conic-gradient mask-composite border`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/Clenio21_stale-sloth-57.html#L47)
- [`Toggle-switches/njesenberger_brave-firefox-90.html:48` — `mask-image clipping`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/njesenberger_brave-firefox-90.html#L48)
- [`Patterns/csemszepp_nasty-snake-68.html:21` — `repeating-conic-gradient pattern`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Patterns/csemszepp_nasty-snake-68.html#L21)
