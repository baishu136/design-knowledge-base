# 计费周期子选择器（5101）

`smooth-option-switcher.component.billing-menu` · source-verified · 无头 Chromium 156 的两份静态参考页，覆盖选中、插值、键盘与减弱动态。快速往返出现误命中，详见运行记录。

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5101) · [打开 HTML 演示](../../animations/primary-glide/examples/switcher.html) · [示例范围与验证](../../animations/primary-glide/examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

依附于 Premium 的月付和年付选择，收起时保留当前值并作为预览。

## 结构

version-menu 包含两个等分标签、分隔点和一个绝对定位浅色底块。组输入在视觉层前方，菜单不是独立弹窗。

## 参数

相对右半区占满，收起显示 0.6 倍，gap 8px，点宽 4px。次底块为菜单的 48%×80%，横向 left 在 2% 和 50% 间切换。

## 交互状态

默认月付，展开后选中项黑字，另一项 #b8b8b8。收起时未显示选中底。悬停和按压没有独立状态动画，未声明 disabled。无障碍版在对应可见标签画焦点环。

## 输入、输出与状态

mode 控制可见性，version 控制左右位置。周期 change 不自动改变方案。生产示例有明确 value 与可读名称。

## 反馈与生命周期

收起时保留版本单选状态，稳定后再次进入恢复旧位置。收起中的点击可能穿到周期标签。禁用动画时最终选中仍应正确。

## 框架无关迁移

把 rememberedCycle 与 effectiveCycle 分开。次组隐藏时屏蔽焦点和点击，切勿靠透明度禁用命中。没有次级含义时改为单组。

## 最小用法（说明性片段，未编译）

```
(premium, annual) → 选 Free → 内部仍为 annual，业务结果不含周期 → 重开恢复 annual
```

## 限制

不能独立承担多级导航、浮层菜单或单独价格提交。与主控共用固定 ID 的多实例会冲突。

## 源码

- [`skills/smooth-option-switcher/references/example.html:14` — `mode + version`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/example.html#L14)
- [`skills/smooth-option-switcher/references/styles.css:77` — `.version-menu {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L77)
- [`skills/smooth-option-switcher/references/styles.css:107` — `.dot {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L107)
- [`skills/smooth-option-switcher/references/styles.css:114` — `.menu-slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L114)
- [`skills/smooth-option-switcher/references/styles.css:144` — `#premium:checked ~ .btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L144)
- [`skills/smooth-option-switcher/references/styles.css:169` — `#premium:checked ~ #monthly:checked`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L169)
- [`skills/smooth-option-switcher/references/styles.css:175` — `#premium:checked ~ #annual:checked`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L175)
- [`skills/smooth-option-switcher/references/styles.css:181` — `#annual:checked ~ .btn-wrapper .menu-slider`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L181)
- [`skills/smooth-option-switcher/references/production.css:26` — `#free:checked ~ #monthly`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L26)
- [`skills/smooth-option-switcher/references/accessible.html:13` — `fieldset.switcher-field`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/accessible.html#L13)
- [`skills/smooth-option-switcher/references/production.md:5` — `## Native controls and focus`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.md#L5)
