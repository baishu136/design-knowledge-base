# driver-js

在现有页面上移动聚焦区域，并用提示卡说明下一步。重点是目标几何、提示时机和受阻反馈。

分析版本：1.14.0 / master / `7c442ae7e2722585de297ffe97b6e3e99e951b45`。202 个文本源文件参与全仓候选扫描；425 条词法命中不等于 425 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#driver-js) · [本项目预览清单](../../previews/driver-js/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [分步聚焦提示（1301）](components/guided-spotlight/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1301) · [HTML 演示](components/guided-spotlight/examples/demo.html)

## 动画

- [聚焦洞口移动与中途换卡（1801）](animations/stage-transfer/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1801) · [HTML 演示](components/guided-spotlight/examples/demo.html)
- [受阻轻摇与静态位置闪边（1802）](animations/blocked-nudge/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1802) · [HTML 演示](components/guided-spotlight/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
