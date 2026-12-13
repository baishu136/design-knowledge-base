# materials

外轨与滑块采用 999px 胶囊圆角。外轨用 1.5px 实线和三层黑色外投影。按水平偏移、垂直偏移、模糊半径、扩展半径、透明度排列如下。

| x | y | blur | spread | alpha |
|---:|---:|---:|---:|---:|
| 0 | 6 | 12 | 0（省略） | 0.10 |
| 0 | 20 | 40 | −5 | 0.08 |
| 0 | 20 | 60 | −10 | 0.06 |

长度单位为 CSS px。没有动画化这些阴影，也没有实时背景模糊。Premium 标签淡出，圆点收窄并淡出，次滑块显现。分析上，宽软阴影扩大绘制范围，密排多个实例时应测重绘和裁切。opacity 为零的节点仍需单独处理点击。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；见[浏览器验证记录](../references/browser-checks.md)。

- [`skills/smooth-option-switcher/references/styles.css:19` — `.btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L19)
- [`skills/smooth-option-switcher/references/styles.css:114` — `.menu-slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L114)
- [`skills/smooth-option-switcher/references/styles.css:131` — `.slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L131)
- [`skills/smooth-option-switcher/references/styles.css:144` — `#premium:checked ~ .btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L144)
- [`skills/smooth-option-switcher/references/README.md:36` — `## Reconstructed, not extracted`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L36)
