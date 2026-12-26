# ui-moments

无彩极简交互 UI 与动效图鉴：由观默（Guanmo）维护，原创核心含 36 款零依赖触觉控件、18 款参数化纯 CSS 加载器与共享解析阻尼弹簧/手势容错引擎；另附 Fluent UI 与 Meta Astryx 第三方集成示例（不归入原创设计语言）。

分析版本：0.1.0 / main / `a82d4693aa965034e676f0abf3bd4fcbdac8243c`。122 个文本源文件参与全仓候选扫描；369 条词法命中不等于 369 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#ui-moments) · [本项目预览清单](../../previews/ui-moments/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [Ink Switch 墨滴开关（8101）](components/ink-switch/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8101) · [HTML 演示](components/ink-switch/examples/demo.html)
- [Detent Dial 刻度旋钮（8102）](components/detent-dial/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8102) · [HTML 演示](components/detent-dial/examples/demo.html)
- [Hold to Confirm 长按确认（8103）](components/hold-confirm/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8103) · [HTML 演示](components/hold-confirm/examples/demo.html)
- [Odometer Stepper 滚轮步进器（8104）](components/odometer-stepper/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8104) · [HTML 演示](components/odometer-stepper/examples/demo.html)
- [Notch Slider 档位滑块（8105）](components/notch-slider/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8105) · [HTML 演示](components/notch-slider/examples/demo.html)
- [Radial Menu 扇形菜单（8106）](components/radial-menu/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8106) · [HTML 演示](components/radial-menu/examples/demo.html)

## 动画

- [墨滴开关扩散与滑块挤压（8611）](animations/ink-bleed-switch/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8611) · [HTML 演示](components/ink-switch/examples/demo.html)
- [刻度旋钮解析阻尼弹簧与吸合（8612）](animations/detent-spring-dial/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8612) · [HTML 演示](components/detent-dial/examples/demo.html)
- [长按蓄力填充、预警微颤与收缩对勾（8613）](animations/hold-tremble-confirm/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8613) · [HTML 演示](components/hold-confirm/examples/demo.html)
- [机械滚轮数字循环与长按加速（8614）](animations/odometer-digit-roll/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8614) · [HTML 演示](components/odometer-stepper/examples/demo.html)
- [果冻方块二维橡皮筋与定向拉伸回弹（8615）](animations/jelly-directional-stretch/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8615) · [HTML 演示](animations/jelly-directional-stretch/preview/demo.html)
- [滑动确认末端磁吸与速度阈值判定（8616）](animations/swipe-velocity-confirm/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8616) · [HTML 演示](animations/swipe-velocity-confirm/preview/demo.html)
- [点赞爆发四轨联动与无重叠滚数（8617）](animations/like-burst-feedback/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8617) · [HTML 演示](animations/like-burst-feedback/preview/demo.html)
- [纸张折叠 3D 透视折页加载器（8618）](animations/paper-fold-loader/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8618) · [HTML 演示](animations/paper-fold-loader/preview/demo.html)
- [Tide Progress 潮汐液面进度（8619）](animations/tide-progress/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8619) · [HTML 演示](animations/tide-progress/preview/demo.html)
- [Leaf Tabs 3D 翻页选项卡（8620）](animations/leaf-tabs/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8620) · [HTML 演示](animations/leaf-tabs/preview/demo.html)
- [Pull Cord 阻尼拉绳开关（8621）](animations/pull-cord/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8621) · [HTML 演示](animations/pull-cord/preview/demo.html)
- [Merge Drops 磁吸融球液滴（8622）](animations/merge-drops/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8622) · [HTML 演示](animations/merge-drops/preview/demo.html)
- [Elastic String 弹性拨动琴弦（8623）](animations/elastic-string/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8623) · [HTML 演示](animations/elastic-string/preview/demo.html)

## 完成边界

全站共 325 项（主图鉴 144 精选 + 181 按需），其中原创零依赖资产为 36 款交互控件与 18 款加载器。本轮完成站点设计系统、共享手势容错与解析阻尼弹簧引擎、6 个原创组件与 8 组动效建档。上游自带完整 Playwright 套件但本轮保持严格只读未运行上游构建/测试，所有源码条目为 source-verified；本库另行独立重写离线 HTML 演示并单独验证。
