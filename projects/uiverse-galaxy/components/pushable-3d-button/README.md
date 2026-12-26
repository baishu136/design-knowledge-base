# 3D 立体按压按钮（7101）

`uiverse-galaxy.component.pushable-3d-button` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7101) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

需要强烈物理按压反馈的主操作触发按钮（来源 Buttons/cssbuttons-io_evil-monkey-41.html，作者 cssbuttons-io）。

## 结构

原生 <button> 内顺序叠放三层 <span>：底层 .shadow（绝对投影）、中层 .edge（弧面深色底座）、顶层 .front（相对定位撑起盒模型的盖板层）。

## 参数

三层圆角 12px；.front 内距 12px 27px、字号 1.1rem、底色 hsl(345deg 100% 47%)、初始 translateY(-4px)；.shadow 初始 translateY(2px)、色值 25% 黑；outline-offset 4px。

## 交互状态

静止（-4px/2px，松手回弹 600ms）；悬停（亮度 110%、顶面预抬至 -6px、阴影 4px，250ms 过冲）；按压（-2px/1px，34ms）；键盘焦点保留轮廓而鼠标点击隐藏。未定义 disabled 态。

## 输入、输出与状态

复用原生 <button> 的点击/提交/键盘 Enter & Space 事件与 type/disabled 属性；无 JS 状态接口。

## 反馈与生命周期

三层位移纯靠 CSS 状态伪类切换，节点常驻不卸载，中途松手无缝反向；touch-action: manipulation 避免双击缩放延迟。

## 框架无关迁移

必须移除顶层裸标签 button { 选择器污染，改为专属根类或 Shadow DOM；以宿主 HSL 色阶派生三层色彩；补充 :disabled 压平态与 prefers-reduced-motion 降级。

## 最小用法（说明性片段，未编译）

```
<button type="button" class="pushable-btn"><span class="shadow"></span><span class="edge"></span><span class="front">Click me</span></button>
```

## 限制

密集工具栏图标按钮、行内文字链接、上方无 6px 溢出余量的紧凑表格单元格。

## 源码

- [`Buttons/cssbuttons-io_evil-monkey-41.html:18` — `button (3D pushable root)`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L18)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:28` — `.shadow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L28)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:45` — `.edge`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L45)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:59` — `.front`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L59)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:72` — `button:hover .front`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L72)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:79` — `button:active .front`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L79)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:95` — `button:focus:not(:focus-visible)`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L95)
