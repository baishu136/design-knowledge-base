# rough-notation

用手绘笔迹强调网页中的内容。按真实文本行宽和笔画长度分配时间，支持多目标顺序标注。

分析版本：0.5.1 / master / `668ba82ac89c903d6f59c9351b9b85855da9882c`。6 个文本源文件参与全仓候选扫描；62 条词法命中不等于 62 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#rough-notation) · [本项目预览清单](../../previews/rough-notation/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [行内手绘标注（2301）](components/inline-markup/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2301) · [HTML 演示](components/inline-markup/examples/demo.html)

## 动画

- [双向回笔下划线（2801）](animations/return-stroke/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2801) · [HTML 演示](components/inline-markup/examples/demo.html)
- [多行荧光笔分段扫过（2802）](animations/line-highlight/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2802) · [HTML 演示](components/inline-markup/examples/demo.html)
- [多目标标注顺序接力（2803）](animations/group-sequence/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2803) · [HTML 演示](components/inline-markup/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
