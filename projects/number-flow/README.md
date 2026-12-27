# number-flow

分位滚动的数字显示组件，分别处理字形、符号和宽度。适合价格与统计读数。

分析版本：0.6.2 / main / `41c1be83b2180b28a4e56c42a8fea37f4cdaad63`。231 个文本源文件参与全仓候选扫描；281 条词法命中不等于 281 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#number-flow) · [本项目预览清单](../../previews/number-flow/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [分位数字读数（2201）](components/number-display/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2201) · [HTML 演示](components/number-display/examples/demo.html)

## 动画

- [趋势进位与低位整圈滚动（2701）](animations/digit-carry/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2701) · [HTML 演示](components/number-display/examples/demo.html)
- [跨千位的宽度补偿与符号交接（2702）](animations/width-reflow/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2702) · [HTML 演示](components/number-display/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
