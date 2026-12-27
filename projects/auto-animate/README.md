# auto-animate

监听父容器及直接子项的布局变化，自动选择移位、新增与删除轨道。适合动态表单和短列表。

分析版本：0.11.0 / master / `cdaef5660220f562770f84fec6733a13b97438e8`。168 个文本源文件参与全仓候选扫描；140 条词法命中不等于 140 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#auto-animate) · [本项目预览清单](../../previews/auto-animate/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [自动让位列表容器（3201）](components/animated-list/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3201) · [HTML 演示](components/animated-list/examples/demo.html)

## 动画

- [重排位移与锚边修正（3701）](animations/retain-position/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3701) · [HTML 演示](components/animated-list/examples/demo.html)
- [先让位再显现（3702）](animations/delayed-add/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3702) · [HTML 演示](components/animated-list/examples/demo.html)
- [原位退出与邻项补位（3703）](animations/pinned-remove/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3703) · [HTML 演示](components/animated-list/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
