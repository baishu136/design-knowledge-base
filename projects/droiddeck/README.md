# droiddeck

面向触摸、鼠标与手柄焦点的游戏启动器：深色分层底、双强调色渐变、可滑移焦点环、按钮原点扩张与场景升降面板；另有White Red浅色、True Black和动态RGB主题。分析对象为Android启动器UI，不将所承载的Steam/KDE桌面认作自身组件。

分析版本：0.7.1 / main / `f65e7a3d436bee56f32626dc3536708d12e43162`。2112 个文本源文件参与全仓候选扫描；1458 条词法命中不等于 1458 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#droiddeck) · [本项目预览清单](../../previews/droiddeck/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [PrimaryButton（4106）](components/primary-button/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4106) · [HTML 演示](components/primary-button/examples/demo.html)
- [FocusGlideHost与glideBorder（4103）](components/focus-host/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4103) · [HTML 演示](components/focus-host/examples/demo.html)
- [TabStrip与BumperKey（4107）](components/tab-strip/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4107) · [HTML 演示](components/tab-strip/examples/demo.html)
- [LiftHero（4105）](components/lift-hero/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4105) · [HTML 演示](components/lift-hero/examples/demo.html)
- [CardDetailHost（4101）](components/card-detail-host/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4101) · [HTML 演示](components/card-detail-host/examples/demo.html)
- [ColorPickerDialog（4102）](components/color-picker/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4102) · [HTML 演示](components/color-picker/examples/demo.html)
- [LauncherLayout与AppScale（4104）](components/launcher-layout/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4104) · [HTML 演示](components/launcher-layout/examples/demo.html)

## 动画

- [保留速度的焦点环追随（4613）](animations/focus-glide/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4613) · [HTML 演示](components/focus-host/examples/demo.html)
- [标签选中背景的先后缘弹性（4612）](animations/chip-glide/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4612) · [HTML 演示](animations/chip-glide/preview/demo.html)
- [按钮四边扩张到启动场景（4615）](animations/launch-flood/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4615) · [HTML 演示](animations/launch-flood/preview/demo.html)
- [卡片至详情容器过渡（4618）](animations/page-flood/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4618) · [HTML 演示](components/card-detail-host/examples/demo.html)
- [主按钮按压与高亮光晕（4611）](animations/button-press/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4611) · [HTML 演示](components/primary-button/examples/demo.html)
- [场景升降面板与内容错峰（4616）](animations/lift-sheet/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4616) · [HTML 演示](components/lift-hero/examples/demo.html)
- [量化更新的动态RGB主题（4614）](animations/inner-gamer/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4614) · [HTML 演示](animations/inner-gamer/preview/demo.html)
- [品牌形变旋转加载器（4617）](animations/logo-throbber/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4617) · [HTML 演示](animations/logo-throbber/preview/demo.html)
- [会话Activity上下交接（4619）](animations/session-activity/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4619) · [HTML 演示](animations/session-activity/preview/demo.html)
- [胶囊按钮延展为阶梯菜单（4620）](animations/step-out/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4620) · [HTML 演示](animations/step-out/preview/demo.html)
- [34 枚分形冰晶与 46 片碎冰崩落（4621）](animations/frost-freeze-thaw/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4621) · [HTML 演示](animations/frost-freeze-thaw/preview/demo.html)
- [斜向封面墙波纹与 3D 弹跳硬币（4622）](animations/empty-library-coin-ripple/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4622) · [HTML 演示](animations/empty-library-coin-ripple/preview/demo.html)
- [顶部幕帘面板与解耦弹性按钮（4623）](animations/drop-sheet/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4623) · [HTML 演示](animations/drop-sheet/preview/demo.html)
- [胶囊坍缩与速度拉伸飞点交接（4624）](animations/flight-dot-hop/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4624) · [HTML 演示](animations/flight-dot-hop/preview/demo.html)

## 完成边界

核心资料可检索；原项目未构建、未运行、未录屏。完整候选清单在 references/animation-discovery.json；业务页面、依赖默认值和设备行为仍需后续深化。不要将“源码确认”理解为“运行效果确认”。
