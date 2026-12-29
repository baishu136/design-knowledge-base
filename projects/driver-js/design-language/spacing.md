# spacing

目标边缘扩展 10px，圆角先限制为半宽或半高以内再向下取整。卡片宽度默认 250–300px，内距 15px。窄屏需按可用宽度限宽，避免挡住目标。

[参数表](tokens.json)

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`packages/driver/src/core/context.ts:90` — `defaults`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/core/context.ts#L90)
- [`packages/driver/src/tour/highlight.ts:117` — `transferHighlight`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/highlight.ts#L117)
- [`packages/driver/src/tour/highlight.ts:142` — `isHalfwayThrough`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/highlight.ts#L142)
- [`packages/driver/src/overlay/overlay.ts:23` — `transitionStage`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/overlay/overlay.ts#L23)
- [`packages/driver/src/overlay/stage.ts:38` — `stageCutout`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/overlay/stage.ts#L38)
- [`packages/driver/src/core/utils.ts:36` — `easeInOutQuad`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/core/utils.ts#L36)
- [`packages/driver/src/styles/driver.css:47` — `animate-fade-in`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/driver.css#L47)
- [`packages/driver/src/styles/popover.css:24` — `.driver-popover`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/popover.css#L24)
- [`packages/driver/src/styles/popover.css:57` — `title`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/popover.css#L57)
- [`packages/driver/src/styles/popover.css:94` — `description`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/popover.css#L94)
- [`packages/driver/src/renderer/controls.ts:15` — `nudgeIfGated`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/renderer/controls.ts#L15)
- [`packages/driver/src/tour/nudge.ts:45` — `nudge`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/nudge.ts#L45)
- [`packages/driver/src/tour/nudge.ts:16` — `untilAnimationEnds`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/nudge.ts#L16)
- [`packages/driver/src/styles/driver.css:81` — `driver-nudge-shake`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/driver.css#L81)
- [`packages/driver/src/styles/driver.css:104` — `driver-nudge-flash`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/driver.css#L104)
- [`packages/driver/src/styles/driver.css:124` — `reduced shake`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/driver.css#L124)
- [`packages/driver/src/core/engine.ts:381` — `driver.nudge`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/core/engine.ts#L381)
- [`packages/driver/src/tour/highlight.ts:266` — `destroyHighlight`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/highlight.ts#L266)
