# cherry-studio

内容优先的多栏AI工作台：中性应用外壳、表面色分层、可调整导航与资源栏；共享Shadcn语义桥接内部cs-* providers，支持运行时主题输入。

分析版本：2.2.2 / main / `c3263227592ad14313da2b4153bf88502c466454`。9949 个文本源文件参与全仓候选扫描；1130 条词法命中不等于 1130 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#cherry-studio) · [本项目预览清单](../../previews/cherry-studio/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [Shadcn Button（3101）](components/button/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3101) · [HTML 演示](components/button/examples/demo.html)
- [Radix Dialog（3102）](components/dialog/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3102) · [HTML 演示](components/dialog/examples/demo.html)
- [PageSidebar（3103）](components/resource-pane/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3103) · [HTML 演示](components/resource-pane/examples/demo.html)
- [应用Sidebar宽度策略（3104）](components/sidebar-width-policy/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3104) · [HTML 演示](components/sidebar-width-policy/examples/demo.html)

## 动画

- [资源栏宽度展开（3614）](animations/resource-pane/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3614) · [HTML 演示](components/resource-pane/examples/demo.html)
- [Dialog内容与遮罩（3612）](animations/dialog/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3612) · [HTML 演示](components/dialog/examples/demo.html)
- [方向感知选择浮层（3615）](animations/selector-shell/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3615) · [HTML 演示](animations/selector-shell/preview/demo.html)
- [输入框归位反馈（3611）](animations/composer-dock/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3611) · [HTML 演示](animations/composer-dock/preview/demo.html)
- [可取消的阅读定位滚动（3616）](animations/smooth-scroll/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3616) · [HTML 演示](animations/smooth-scroll/preview/demo.html)
- [文字流光等待态（3617）](animations/text-shimmer/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3617) · [HTML 演示](animations/text-shimmer/preview/demo.html)
- [用量格子入场（3613）](animations/heatmap-entry/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3613) · [HTML 演示](animations/heatmap-entry/preview/demo.html)
- [搜索框展开与延后交还入口（3618）](animations/search-reveal/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3618) · [HTML 演示](animations/search-reveal/preview/demo.html)
- [8 弹簧解析弧线 AI 指针（3619）](animations/browser-cursor-spring/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3619) · [HTML 演示](animations/browser-cursor-spring/preview/demo.html)
- [马赛克色块骨架溶解显现（3620）](animations/painting-skeleton-reveal/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3620) · [HTML 演示](animations/painting-skeleton-reveal/preview/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
