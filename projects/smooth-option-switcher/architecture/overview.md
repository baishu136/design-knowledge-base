# overview

## 包装与运行边界

.claude-plugin/plugin.json 给出 1.0.0 和作者，SKILL.md 是适配指导，agents/openai.yaml 描述技能入口。实际视觉实现集中在 references。无需安装该插件即可单独查看页面。

| 页面 | 读取顺序 | 实现范围 |
|---|---|---|
| example.html | styles.css | 还原演示，原生嵌套 CSS、hidden 单选框 |
| accessible.html | styles.css 后接 production.css | 原生可聚焦表单、响应宽度与减少动态 |
| scripts/verify.cjs | Node、Playwright、浏览器 | 开发验证，页面不依赖这个脚本 |

四个 input 与视觉层必须同父且顺序满足后续兄弟选择器。原生 checked 由浏览器持有。标签负责触发，样式负责投影。框架接入时给每个实例独立的组名和关联 ID，CSS 状态选择器同步更新。仅包住四个 input 会破坏跨兄弟匹配。

**迁移建议**　在宿主组件内以 (plan, rememberedCycle) 为唯一状态，选择结果通过 change 上报。动画节点保留身份，无需数组重排、计时器或每帧读取 DOM。生产版仍需要支持嵌套 CSS 的浏览器或宿主构建期展开。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；见[浏览器验证记录](../references/browser-checks.md)。

- [`.claude-plugin/plugin.json:4` — `version`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/.claude-plugin/plugin.json#L4)
- [`skills/smooth-option-switcher/agents/openai.yaml:2` — `display_name`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/agents/openai.yaml#L2)
- [`skills/smooth-option-switcher/SKILL.md:24` — `## Preserve the interaction`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/SKILL.md#L24)
- [`skills/smooth-option-switcher/references/example.html:14` — `mode + version`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/example.html#L14)
- [`skills/smooth-option-switcher/references/accessible.html:13` — `fieldset.switcher-field`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/accessible.html#L13)
- [`skills/smooth-option-switcher/references/production.md:29` — `## Scoped instances and framework integration`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.md#L29)
- [`skills/smooth-option-switcher/scripts/verify.cjs:103` — `rapid round trips`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/scripts/verify.cjs#L103)
