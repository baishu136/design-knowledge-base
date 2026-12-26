# mihon

以书库与沉浸阅读为中心：Material 语义配色、多套主题和 AMOLED 覆盖；内容密集的列表/网格与可隐藏阅读工具栏共存。阅读器仍包含 Android View 路径，不能将项目整体视为纯 Compose。

分析版本：0.21.3 / main / `4823ba69ca65fa707fb89406f3a4c43c9e0053dd`。1188 个文本源文件参与全仓候选扫描；202 条词法命中不等于 202 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#mihon) · [本项目预览清单](../../previews/mihon/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [AdaptiveSheet（2101）](components/adaptive-sheet/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2101) · [HTML 演示](components/adaptive-sheet/examples/demo.html)
- [CollapsibleBox（2102）](components/collapsible-box/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2102) · [HTML 演示](components/collapsible-box/examples/demo.html)
- [TwoPanelBox（2104）](components/two-panel/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2104) · [HTML 演示](components/two-panel/examples/demo.html)
- [CombinedCircularProgressIndicator（2103）](components/combined-progress/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2103) · [HTML 演示](components/combined-progress/examples/demo.html)

## 动画

- [自适应面板锚点进出（2611）](animations/adaptive-sheet/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2611) · [HTML 演示](components/adaptive-sheet/examples/demo.html)
- [沉浸阅读控制层（2615）](animations/reader-bars/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2615) · [HTML 演示](animations/reader-bars/preview/demo.html)
- [快滚条显隐与拖动（2614）](animations/fast-scroller/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2614) · [HTML 演示](animations/fast-scroller/preview/demo.html)
- [持续旋转的确定进度（2613）](animations/combined-progress/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2613) · [HTML 演示](components/combined-progress/examples/demo.html)
- [交互驱动的按钮高度过渡（2612）](animations/button-elevation/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2612) · [HTML 演示](animations/button-elevation/preview/demo.html)
- [页面共享轴过渡（2616）](animations/shared-axis-navigation/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2616) · [HTML 演示](animations/shared-axis-navigation/preview/demo.html)
- [双边预测返回与取消回落（2617）](animations/predictive-back/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2617) · [HTML 演示](animations/predictive-back/preview/demo.html)
- [笔记更新时淡入与自适应高度（2618）](animations/notes-reflow/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2618) · [HTML 演示](animations/notes-reflow/preview/demo.html)
- [多态波浪章节下载指示器（2619）](animations/chapter-download-wavy/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2619) · [HTML 演示](animations/chapter-download-wavy/preview/demo.html)
- [导航矢量变形与三圆点波浪（2620）](animations/nav-avd-morph/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2620) · [HTML 演示](animations/nav-avd-morph/preview/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
