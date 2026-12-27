# paper-onboarding

由分页点发起的引导页换色。背景扩散、分页选中与内容交替分别计时。Podspec 声明 iOS 8.0、tvOS 9.0 起，未验证目标设备兼容性。

分析版本：6.1.5 / master / `6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca`。26 个文本源文件参与全仓候选扫描；210 条词法命中不等于 210 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#paper-onboarding) · [本项目预览清单](../../previews/paper-onboarding/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [扩散式引导分页（7201）](components/intro-pages/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7201) · [HTML 演示](components/intro-pages/examples/demo.html)

## 动画

- [目标分页点向外扩色（7701）](animations/point-flood/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7701) · [HTML 演示](components/intro-pages/examples/demo.html)
- [分页点扩径与轨道平移（7702）](animations/page-focus/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7702) · [HTML 演示](components/intro-pages/examples/demo.html)
- [图文短退长入（7703）](animations/content-exchange/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7703) · [HTML 演示](components/intro-pages/examples/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
