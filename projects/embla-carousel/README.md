# embla-carousel

无预设皮肤的轮播引擎。固定步长模拟与绘制插值分离，提供吸附导航与边缘回拉。分析的是 v9 候选版。

分析版本：9.0.0-rc04 / master / `c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd`。2730 个文本源文件参与全仓候选扫描；3420 条词法命中不等于 3420 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#embla-carousel) · [本项目预览清单](../../previews/embla-carousel/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [吸附式轮播轨道（4201）](components/snap-rail/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4201) · [HTML 演示](components/snap-rail/examples/demo.html)

## 动画

- [固定步长吸附翻页（4701）](animations/snap-seek/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4701) · [HTML 演示](components/snap-rail/examples/demo.html)
- [非循环边缘阻尼回拉（4702）](animations/edge-return/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4702) · [HTML 演示](components/snap-rail/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
