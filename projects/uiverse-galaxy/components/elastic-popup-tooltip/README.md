# 弹性弹出气泡提示（7106）

`uiverse-galaxy.component.elastic-popup-tooltip` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7106) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

为按钮或术语标签提供回拉过冲弹性跃出的简短提示气泡（来源 Tooltips/elijahgummer_slimy-bobcat-84.html，作者 elijahgummer）。

## 结构

相对定位 .tooltip-container 内含绝对定位气泡 <span class="tooltip"> 与触发标签 <span class="text">。

## 参数

--background #22d3ee；容器 17px、内距 0.7em 1.8em；气泡 14px、宽 120%、圆角 0.3em、white-space: nowrap；初始 top 100% / translateY(-10%) / opacity 0 / pointer-events none；悬停 top -100% / opacity 1；过渡 0.3s cubic-bezier(0.68,-0.55,0.27,1.55)。

## 交互状态

静止隐藏且不阻挡点击；悬停向上弹至正上方显示。缺失 :focus-within、role="tooltip"、Escape 关闭与防碰边翻转。

## 输入、输出与状态

静态文本与 :hover 触发；通过 --background 变量统一定制主色。

## 反馈与生命周期

因曲线 y1=-0.55、y2=1.55，气泡先微沉蓄力再过顶回弹就位；移出指针原路弹回并立即禁交互。

## 框架无关迁移

触发器改为原生 <button> 并通过 aria-describedby 关联 role="tooltip"，增加 :focus-within 与 Esc 关闭；将 top 与 transition:all 改为固定 bottom 配合纯 transform/opacity 消除布局重排；长文案移除 nowrap。

## 最小用法（说明性片段，未编译）

```
<span class="u-tooltip-wrap"><button aria-describedby="tip1">Hover me</button><span id="tip1" role="tooltip" class="u-tooltip">Short hint</span></span>
```

## 限制

富交互 Popover、多段长文、靠近 overflow:hidden 容器顶边且无 Portal 的场景。

## 源码

- [`Tooltips/elijahgummer_slimy-bobcat-84.html:9` — `.tooltip-container`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L9)
- [`Tooltips/elijahgummer_slimy-bobcat-84.html:22` — `.tooltip initial transform`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L22)
- [`Tooltips/elijahgummer_slimy-bobcat-84.html:25` — `.tooltip transition`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L25)
- [`Tooltips/elijahgummer_slimy-bobcat-84.html:37` — `.tooltip-container:hover .tooltip`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L37)
