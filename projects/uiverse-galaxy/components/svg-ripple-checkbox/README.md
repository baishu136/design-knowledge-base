# SVG 描边涟漪复选框（7105）

`uiverse-galaxy.component.svg-ripple-checkbox` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7105) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

保留键盘可访问性并提供精致 SVG 描边与扩散波纹的多选框（来源 Checkboxes/Shoh2008_perfect-mouse-3.html，作者 Shoh2008）。

## 结构

.checkbox-wrapper-33 → <label> 内放 .visuallyhidden 原生 <input type="checkbox">、.checkbox__symbol（含 aria-hidden="true" 的 28×28 SVG 折线与 :after 波纹）及文本。

## 参数

10 个局部变量：--c-primary #5F11E8、--t-base 0.4s、--t-fast 0.2s、--e-out cubic-bezier(.11,.29,.18,.98)；选框 1.5em×1.5em、圆角 0.1em；勾号 stroke-dasharray 30px,31px / dashoffset 31px→0px；波纹终态 scale(20)。

## 交互状态

未选；选中（0.4s 绘勾 + 1.5s 波纹）；取消（0.2s ease-in 快擦）；聚焦（0.25em 柔光环）。缺失 :hover、:disabled 与 indeterminate 态。

## 输入、输出与状态

原生 <input type="checkbox"> 状态与 change 事件；覆写 10 个自定义属性即可调整色板与节奏。

## 反馈与生命周期

进场慢画（400ms）与退场快擦（200ms）形成非对称反馈；波纹仅在进入选中态播一次。

## 框架无关迁移

保留其稀缺的 .visuallyhidden 与 aria-hidden="true" 基线；将 :focus 细化为 :focus-visible、将 <p> 改 <span> 满足 label 规范；在紧凑容器中将 scale(20) 收缩至 scale(8) 防裁切，并补 prefers-reduced-motion 与 :disabled。

## 最小用法（说明性片段，未编译）

```
<div class="checkbox-wrapper-33"><label class="checkbox"><input type="checkbox" class="checkbox__trigger visuallyhidden"><span class="checkbox__symbol"><svg viewBox="0 0 28 28" class="icon-checkbox" aria-hidden="true"><path d="M4 14l8 7L24 7"/></svg></span><span class="checkbox__textwrapper">Agree</span></label></div>
```

## 限制

树形半选父节点（需加横线路径）、数百行同时全选的大表格。

## 源码

- [`Checkboxes/Shoh2008_perfect-mouse-3.html:18` — `.checkbox-wrapper-33 tokens`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L18)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:24` — `--e-out`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L24)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:29` — `.visuallyhidden`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L29)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:91` — `.icon-checkbox path`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L91)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:99` — `checked ripple trigger`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L99)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:106` — `checked stroke draw`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L106)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:110` — `:focus ring`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L110)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:125` — `@keyframes ripple-33`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L125)
