# spacing

外轨声明 395 × 52px、3px 内边距、1.5px 边框，border-box 来自上游补充。主文字层占定位包含块，主滑块占普通流内容区的一半。两者不能共用按外宽除二得到的绝对位移。

设边框盒宽 W，实际单边边框 b，内边距 p。分析推导的主滑块宽为 (W − 2b − 2p) / 2，右侧菜单宽约为 (W − 2b) / 2。次滑块宽为菜单宽的 48%，左右端点各留 2%。文字半格中心是 25% 和 75%，次滑块中心是 26% 和 74%。偏差为菜单宽的 1%，换宽度后需重验。

收起时子项 gap 8px，点宽 4px，展开时同时趋零。两项均为上游补足的起始数值。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；见[浏览器验证记录](../references/browser-checks.md)。

- [`skills/smooth-option-switcher/references/styles.css:19` — `.btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L19)
- [`skills/smooth-option-switcher/references/styles.css:33` — `.main-content {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L33)
- [`skills/smooth-option-switcher/references/styles.css:64` — `.premium {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L64)
- [`skills/smooth-option-switcher/references/styles.css:77` — `.version-menu {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L77)
- [`skills/smooth-option-switcher/references/styles.css:107` — `.dot {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L107)
- [`skills/smooth-option-switcher/references/styles.css:114` — `.menu-slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L114)
- [`skills/smooth-option-switcher/references/styles.css:131` — `.slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L131)
- [`skills/smooth-option-switcher/references/styles.css:181` — `#annual:checked ~ .btn-wrapper .menu-slider`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L181)
- [`skills/smooth-option-switcher/references/production.md:21` — `## Geometry and responsiveness`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.md#L21)
- [`skills/smooth-option-switcher/references/README.md:36` — `## Reconstructed, not extracted`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L36)
