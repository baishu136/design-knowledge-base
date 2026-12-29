# fs-pager-view

iOS 图片分页与只读页码。以可见项中心相对视口的位置驱动九种变换，拖动时可回退到任意中间姿态。

分析版本：0.8.3 / master / `f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48`。39 个文本源文件参与全仓候选扫描；308 条词法命中不等于 308 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#fs-pager-view) · [本项目预览清单](../../previews/fs-pager-view/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [可拖动变换分页器（3301）](components/transform-pager/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3301) · [HTML 演示](components/transform-pager/examples/demo.html)
- [只读分页指示器（3302）](components/page-indicator/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3302) · [HTML 演示](components/page-indicator/examples/demo.html)

## 动画

- [封面透视扇列（3801）](animations/cover-flow/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3801) · [HTML 演示](components/transform-pager/examples/demo.html)
- [立方共边翻页（3802）](animations/cube-turn/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3802) · [HTML 演示](components/transform-pager/examples/demo.html)
- [正反摩天轮（3803）](animations/wheel-orbit/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3803) · [HTML 演示](components/transform-pager/examples/demo.html)
- [重叠与线性卡列（3804）](animations/stack-spacing/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3804) · [HTML 演示](components/transform-pager/examples/demo.html)
- [缩出让位（3805）](animations/zoom-out/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3805) · [HTML 演示](components/transform-pager/examples/demo.html)
- [前页滑开与背页显露（3806）](animations/depth-reveal/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3806) · [HTML 演示](components/transform-pager/examples/demo.html)
- [原位交叠淡换（3807）](animations/cross-fade/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3807) · [HTML 演示](components/transform-pager/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
