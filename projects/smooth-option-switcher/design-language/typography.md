# typography

body 的演示字体为 700、16 CSS px、Arial 及 sans-serif 后备。上游报告字体未从视频辨认，行高没有单独给出。没有标题或正文级别表。

Premium 的 8px 顶部内边距为下方的缩小预览留出位置。周期字在收起时随父层缩放到 0.6，布局字号未改。分析上，16 × 0.6 仅是几何等效值，不能作为新字号或实际字形高度。

**迁移建议**　先测试最长本地化文本和系统字号，再决定是否保留预览。若两列装不下，给次级组选独立行，保留现有选择，避免硬裁切。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；见[浏览器验证记录](../references/browser-checks.md)。

- [`skills/smooth-option-switcher/references/styles.css:8` — `font: 700`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L8)
- [`skills/smooth-option-switcher/references/styles.css:64` — `.premium {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L64)
- [`skills/smooth-option-switcher/references/styles.css:77` — `.version-menu {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L77)
- [`skills/smooth-option-switcher/references/README.md:50` — `## Standalone additions and limitations`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L50)
- [`skills/smooth-option-switcher/references/production.md:21` — `## Geometry and responsiveness`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.md#L21)
