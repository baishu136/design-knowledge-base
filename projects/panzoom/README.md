# panzoom

平移与缩放控制器。将滚轮、双指和按钮输入映射到统一的内容坐标系。

分析版本：4.6.2 / main / `1c8de6bc5d644419f22319243cb013aa2dda9ef7`。44 个文本源文件参与全仓候选扫描；6 条词法命中不等于 6 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#panzoom) · [本项目预览清单](../../previews/panzoom/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [焦点缩放视窗（5201）](components/zoom-viewport/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5201) · [HTML 演示](components/zoom-viewport/examples/demo.html)

## 动画

- [指针锚定滚轮缩放（5701）](animations/focal-zoom/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5701) · [HTML 演示](components/zoom-viewport/examples/demo.html)
- [指数步进与居中复位（5702）](animations/step-reset/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5702) · [HTML 演示](components/zoom-viewport/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
