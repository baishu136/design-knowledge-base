# 原生代理可搜索无障碍下拉选择器（9603）

`token-monitor.component.accessible-searchable-select` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9603) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

替换样式割裂的原生 `<select>`，同时严格保留原生 `<select>` 作为表单值、禁用态与 `input`/`change` 事件唯一真相源；支持图标、字体预览、描述、分组与长列表自动搜索。

## 结构

隐藏原生 `<select hidden>` + 触发按钮 `<button role="combobox" class="select-control-trigger">` + 顶层 `<div class="select-control-popup" popover="manual">`（自动阈值以上含 `<input type="search" role="combobox">` + `<div role="listbox">` + 空态 `<div role="status">`）。

## 参数

定位边距 gutter=8px、触发间隙 gap=4px、默认最大高 320px、空间不足自动向上翻转（`data-side="top|bottom"`）；含描述/搜索框最小宽 220px、初始上限 360px 且不越视口；`searchable="auto"` 在 `options.length >= 12` 时启用搜索；键入前置检索超时 700ms；焦点环 `2px solid rgba(var(--accent-rgb), 0.65)` 偏移 2px。

## 交互状态

closed、open-below / open-above、hover（非触屏指针高亮）、keyboard-highlight、disabled（opacity 0.5）、invalid（`aria-invalid="true"` 橙框 `--orange`）、filtered-empty。

## 输入、输出与状态

`enhance(select, { getOptionMeta, getValueLabel, minPopupWidth, maxPopupHeight, align, searchable, searchLabel, emptyLabel })` 返回 `{ sync, open, close, destroy }`；外层滚动/缩放/可见性变化单帧 rAF 重定位或安全关闭。

## 反馈与生命周期

文档级 `WeakMap` 互斥仅保留一个打开弹层；选中后同步写回原生 `select.value` 并派发冒泡 `input` 与 `change`；销毁时完整还原原始 `<select>` 属性与事件。

## 框架无关迁移

零依赖纯标准 DOM 实现，可直接迁入任意 Web/Electron/Tauri 应用；若需兼容无 Popover API 环境，仅需把 `showPopover/hidePopover` 替换为 Portal + `z-index`。

## 最小用法（说明性片段，未编译）

```
const ctrl = TokenMonitorSelectControl.enhance(selectEl, {
  searchable: "auto", maxPopupHeight: 320, align: "start",
  getOptionMeta: (opt) => ({ description: opt.dataset.desc })
});
```

## 限制

显式拒绝 `<select multiple>` 或 `size > 1` 的多选列表框；依赖支持原生 Popover API 的现代内核。

## 源码

- [`src/electron/renderer/selectControl.js:33` — `popupPosition`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/selectControl.js#L33)
- [`src/electron/renderer/selectControl.js:134` — `hasSearch`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/selectControl.js#L134)
- [`src/electron/renderer/selectControl.js:504` — `typeahead timeout`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/selectControl.js#L504)
- [`src/electron/renderer/styles.css:4239` — `.select-control-trigger:focus-visible`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L4239)
- [`src/electron/renderer/styles.css:4270` — `.select-control-popup surface`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L4270)
