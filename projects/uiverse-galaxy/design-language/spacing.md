# spacing

全仓 **61.4%（2,333 份）** 声明了固定 `px` 宽高，带有明显的 Uiverse 编辑器模板痕迹（例如大量卡片为 `190px × 254px`，输入框常见 `200px`，开关常见 `46px × 24px`）。

另一派（1,070 份）用 `em` 或局部 `calc()` 保持等比缩放，如 `Galahhad_modern-quail-75.html` 用 `--switch-offset: calc((var(--switch-height) - var(--circle-diameter)) / 2)` 居中滑块，`njesenberger_brave-firefox-90.html` 以 `--knob-size: 1.75em` 全量缩放，`Allyhere_strong-pug-22.html` 显式设 `min-height: 44px` 保障触控热区。`Patterns/` 全部使用 `100%` 填充加瓦片单元 `--s`（如 `75px`）。

**分析**：迁移到业务系统前应将固定宽高改写为 `min-width`/`min-height`/`aspect-ratio`，避免文案折行溢框。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Toggle-switches/Galahhad_modern-quail-75.html:22` — `.switch custom properties`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L22)
- [`Toggle-switches/njesenberger_brave-firefox-90.html:18` — `skeuomorphic lever knob`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/njesenberger_brave-firefox-90.html#L18)
- [`Buttons/Allyhere_strong-pug-22.html:15` — `.btn-donate min-height`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/Allyhere_strong-pug-22.html#L15)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:55` — `.front padding`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L55)
- [`Cards/joe-watson-sbf_little-goat-24.html:19` — `.flip-card`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L19)
- [`Patterns/csemszepp_nasty-snake-68.html:8` — `pattern tile unit`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Patterns/csemszepp_nasty-snake-68.html#L8)
