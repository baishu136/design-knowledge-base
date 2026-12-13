# 方案分段选择器（5102）

`smooth-option-switcher.component.plan-switcher` · source-verified · 无头 Chromium 156 的两份静态参考页，覆盖选中、插值、键盘与减弱动态。快速往返出现误命中，详见运行记录。

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5102) · [打开 HTML 演示](../../animations/primary-glide/examples/switcher.html) · [示例范围与验证](../../animations/primary-glide/examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

二选一方案，只有付费档需要周期。包含一个常驻的计费子组件。

## 结构

两个原生单选组在前，外轨包含文字层与普通流滑块。左右各占一半，右侧叠放父标签与子组件。

## 参数

外框 395×52px，内距 3px，描边 1.5px，圆角 999px，主底黑、轨道近白。无障碍版视口左右合计预留 32px。

## 交互状态

默认 Free 和 Monthly。悬停仅显示指针，按下无独立缩放或选中逻辑，标签激活才改值。选 Premium 后主底向右。未定义禁用皮肤。参考版 hidden 无键盘焦点，无障碍版在 Free 或右容器显示蓝色焦点环。

## 输入、输出与状态

输入为 mode 和 version 两组 checked。输出是浏览器原生 change 和当前选中项，没有上游 JS 回调接口。示例无提交处理。

## 反馈与生命周期

Free 文色与主滑块同步起动。右侧标题消失，保留节点与周期。进入和退出均可重触发，层叠交接有短时误命中风险。

## 框架无关迁移

实现 selectPlan(plan) 并保持 rememberedCycle。主控应在子项消失前恢复焦点。每个实例隔离 radio 名和 label 引用。

## 最小用法（说明性片段，未编译）

```
初始 (free, monthly) → 激活右半区 → (premium, monthly) → 选择年付 → (premium, annual)
```

## 限制

不适合独立多选、网页链接导航、可换行选项集。禁用和错误态需由宿主实现。

## 源码

- [`skills/smooth-option-switcher/references/example.html:14` — `mode + version`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/example.html#L14)
- [`skills/smooth-option-switcher/references/example.html:19` — `visual wrapper`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/example.html#L19)
- [`skills/smooth-option-switcher/references/styles.css:19` — `.btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L19)
- [`skills/smooth-option-switcher/references/styles.css:33` — `.main-content {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L33)
- [`skills/smooth-option-switcher/references/styles.css:144` — `#premium:checked ~ .btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L144)
- [`skills/smooth-option-switcher/references/accessible.html:13` — `fieldset.switcher-field`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/accessible.html#L13)
- [`skills/smooth-option-switcher/references/production.css:35` — `#free:focus-visible`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L35)
- [`skills/smooth-option-switcher/references/production.css:26` — `#free:checked ~ #monthly`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L26)
- [`skills/smooth-option-switcher/references/production.md:5` — `## Native controls and focus`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.md#L5)
- [`skills/smooth-option-switcher/references/production.md:29` — `## Scoped instances and framework integration`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.md#L29)
