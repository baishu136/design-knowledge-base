# 回拉过冲弹性气泡弹出（7616）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7616) · 独立 Web 演示录制，动图经过采样和停帧。

[![回拉过冲弹性气泡弹出（7616）](../../../../previews/uiverse-galaxy/7616.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7616)

ID：`uiverse-galaxy.animation.tooltip-elastic-popup` · source-verified · 原项目未运行

悬停触发器时气泡先微沉蓄力，再以 300ms 弹性过冲跃至正上方并淡入，离开时原路弹回。

适用：活泼风格图标说明、轻量展示页提示。

不适用：高频效率表格（过冲干扰视线）或含交互按钮的复杂 Popover。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](../../components/elastic-popup-tooltip/examples/demo.html) · [范围与验证](../../components/elastic-popup-tooltip/examples/example.json)
