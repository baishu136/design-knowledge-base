# flutter-slidable

列表项两端的侧滑操作面板。相同滑动量可以驱动固定露出、伸展、整组平移或逐项抽屉。版本取自 master 的 pubspec，不代表应用商店发布状态。

分析版本：5.3.0 / master / `1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c`。60 个文本源文件参与全仓候选扫描；565 条词法命中不等于 565 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#flutter-slidable) · [本项目预览清单](../../previews/flutter-slidable/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [侧滑操作行（8201）](components/action-row/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8201) · [HTML 演示](components/action-row/examples/demo.html)

## 动画

- [固定操作层揭示（8701）](animations/behind-reveal/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8701) · [HTML 演示](components/action-row/examples/demo.html)
- [操作区同步伸展（8702）](animations/stretch-reveal/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8702) · [HTML 演示](components/action-row/examples/demo.html)
- [操作组整体滑入（8703）](animations/scroll-reveal/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8703) · [HTML 演示](components/action-row/examples/demo.html)
- [逐项抽屉展开（8704）](animations/drawer-reveal/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8704) · [HTML 演示](components/action-row/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
