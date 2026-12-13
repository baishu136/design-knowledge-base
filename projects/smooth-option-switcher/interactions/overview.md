# overview

## 状态转移

| 输入 | 方案 | 记忆周期 | 生效周期 |
|---|---|---|---|
| 初始化 | Free | Monthly | 无 |
| 点击右半区预览 | Premium | Monthly | Monthly |
| 选择 Annual | Premium | Annual | Annual |
| 等稳定后返回 Free | Free | Annual | 无 |
| 等稳定后重开 | Premium | Annual | Annual |

生效周期是迁移时的业务投影。上游两个页面都没有结算逻辑。参考版 radio 只有 id 和 name，未设置显式 value。无障碍版有 value，CSS 隐藏不会自动禁用表单项。提交前仅在 Premium 时读取周期。

参考版的 hidden 输入无法用键盘访问。无障碍版使用 fieldset、legend、视觉隐藏和 focus-visible。Tab 到主组，方向键选择 Premium，Tab 进入次组，方向键改周期，Shift+Tab 回主组。收起时移除次组输入的显示，保留 checked。宿主主动收起时先将焦点移回主组。

**实测风险**　层叠顺序也参与插值，收起早期的点击可能落到旧标签。[运行记录](../references/browser-checks.md)区分了真实连点和暂停采样。**迁移建议**　点击权限由逻辑状态立即决定，视觉位置、缩放和透明度自行收尾。不要等 transitionend 才提交选择。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；见[浏览器验证记录](../references/browser-checks.md)。

- [`skills/smooth-option-switcher/references/example.html:14` — `mode + version`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/example.html#L14)
- [`skills/smooth-option-switcher/references/accessible.html:13` — `fieldset.switcher-field`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/accessible.html#L13)
- [`skills/smooth-option-switcher/references/production.css:26` — `#free:checked ~ #monthly`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L26)
- [`skills/smooth-option-switcher/references/production.css:35` — `#free:focus-visible`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L35)
- [`skills/smooth-option-switcher/references/production.css:44` — `@media (prefers-reduced-motion: reduce)`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L44)
- [`skills/smooth-option-switcher/references/production.md:5` — `## Native controls and focus`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.md#L5)
- [`skills/smooth-option-switcher/references/styles.css:144` — `#premium:checked ~ .btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L144)
- [`skills/smooth-option-switcher/scripts/verify.cjs:103` — `rapid round trips`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/scripts/verify.cjs#L103)
- [`skills/smooth-option-switcher/references/verification.md:5` — `## Passed checks`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/verification.md#L5)
