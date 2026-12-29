# 分步聚焦提示（1301）

`driver-js.component.guided-spotlight` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1301) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

在真实界面中解释可操作目标

## 结构

宿主目标 + SVG 覆盖层 + 标题、说明、操作按钮组成的浮层

## 参数

目标外扩 10px，最大圆角 5px，主过渡默认 400ms。

## 交互状态

初次显示、换步、等待、受阻、结束。等待态部分文字与页脚透明度 0.55。焦点在换步提交后更新。目标控件悬停和按下由宿主决定。

## 输入、输出与状态

driver({steps, animate, duration, stagePadding, stageRadius})，drive、moveNext、nudge、destroy。回调和矩形刷新须绑定到当前步骤。

## 反馈与生命周期

移动开口并在中点更新说明。操作受阻只提醒，避免误推进。

## 框架无关迁移

分离目标测量与浮层布局，换步时取消旧时钟。关闭后归还焦点。

## 最小用法（说明性片段，未编译）

```
const tour = driver({ steps: [{ element: '#save', popover: { title: '保存草稿' } }] })，待目标挂载后调用 tour.drive()。
```

## 限制

目标 DOM 不稳定、不可聚焦、弹层与宿主争夺焦点的场景。

## 源码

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
