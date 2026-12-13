# colors

## 选中由底块与文字共同表示

| 角色 | 参考版 | 无障碍版覆盖 |
|---|---|---|
| 页面 / 外轨 / 描边 | #fff / #FAFAFA / #e4e4e4 | 沿用 |
| Free 在黑色主滑块上 | #EFEFEF | 沿用 |
| 浅底上的非活动主项和收起预览 | #acacac | #666 |
| 展开后未选周期 / 已选周期 | #b8b8b8 / #000 | 沿用 |
| 主滑块 / 次滑块 | #000 / #FAFAFA，上游还原 | 沿用 |
| 键盘焦点 | 无自定义可见环 | #1769d2 |

production.css 在 styles.css 之后加载。Free 时预览文字继承右半区颜色，展开时周期各自有更具体的规则。没有暗色切换或成功、警告、危险色系统。Token 的 light 表示演示页背景环境，variant 区分基础声明与覆盖层。

**分析**　浅底非活动文字与装饰圆点需随宿主背景校验。变暗的文字不能替代键盘焦点。移植深色主题时先配对滑块底色与其上的前景，再检查过渡中间帧。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；见[浏览器验证记录](../references/browser-checks.md)。

- [`skills/smooth-option-switcher/references/styles.css:19` — `.btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L19)
- [`skills/smooth-option-switcher/references/styles.css:45` — `.free-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L45)
- [`skills/smooth-option-switcher/references/styles.css:64` — `.premium {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L64)
- [`skills/smooth-option-switcher/references/styles.css:114` — `.menu-slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L114)
- [`skills/smooth-option-switcher/references/styles.css:131` — `.slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L131)
- [`skills/smooth-option-switcher/references/styles.css:144` — `#premium:checked ~ .btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L144)
- [`skills/smooth-option-switcher/references/styles.css:169` — `#premium:checked ~ #monthly:checked`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L169)
- [`skills/smooth-option-switcher/references/production.css:31` — `color: #666`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L31)
- [`skills/smooth-option-switcher/references/production.css:35` — `#free:focus-visible`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L35)
