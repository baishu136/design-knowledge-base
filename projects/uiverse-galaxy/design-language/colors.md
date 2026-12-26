# colors

Galaxy 不存在全局色彩 Token 系统。成熟社区作品（全仓 566 份）在根类上声明局部 `--*` 自定义属性实现自给自足换肤，例如 `Galahhad_modern-quail-75.html` 的 `--switch-bg` / `--switch-checked-bg`，以及 `Shoh2008_perfect-mouse-3.html` 的 `--c-primary` 与 10%/20% 透明派生色。

高频色彩策略有三类：
1. **同色相 HSL 明度阶梯**：如 `cssbuttons-io_evil-monkey-41.html` 用 `340deg–345deg` 不同亮度（47% 顶面、32%/16% 侧壁）与半透明黑影营造真实立体键帽。
2. **暗色舞台高饱和发光与渐变**：大量片段假设 `#212121` 深色舞台，使用霓虹单色多层投影（`mayurd8862_bad-newt-60.html`）或深灰表单表面（`alexruix_fat-cobra-72.html`）。
3. **中性浅灰新拟态**：同底色表面配暗/亮双反向外阴影（`adamgiebl_lucky-donkey-6.html`）。

**分析**：浅色宿主直接嵌入假设深色舞台的片段会导致白字失明，迁移时必须把硬编码色值重映射到宿主语义色并复测对比度。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Checkboxes/Shoh2008_perfect-mouse-3.html:18` — `.checkbox-wrapper-33 tokens`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L18)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:59` — `.front`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L59)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:45` — `.edge`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L45)
- [`Toggle-switches/Galahhad_modern-quail-75.html:25` — `--switch-checked-bg`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L25)
- [`Buttons/mayurd8862_bad-newt-60.html:14` — `neon multi-layer glow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/mayurd8862_bad-newt-60.html#L14)
- [`Buttons/adamgiebl_lucky-donkey-6.html:13` — `neumorphism dual shadow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/adamgiebl_lucky-donkey-6.html#L13)
- [`Forms/alexruix_fat-cobra-72.html:68` — `dark login form card`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Forms/alexruix_fat-cobra-72.html#L68)
