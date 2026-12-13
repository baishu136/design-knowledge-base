# DroidDeck · 交互预览

[全部项目](../README.md) · [离线打开](../index.html#droiddeck) · [项目知识库](../../projects/droiddeck/README.md)

点击名称进入 HTML 文件。下载后可在浏览器直接操作。右侧说明包含原实现、来源和验证范围。相同控件承载的不同动画按操作方式区分，独立演示只复现已注明的行为。

## 组件

| 演示文件 | 如何操作 | 资料 |
|---|---|---|
| [CardDetailHost（4101）](../../projects/droiddeck/components/card-detail-host/examples/demo.html) | 点击封面进入详情，再返回并立即打开另一张，检查内容是否被旧回调清除。 | [说明](../../projects/droiddeck/components/card-detail-host/README.md) |
| [ColorPickerDialog（4102）](../../projects/droiddeck/components/color-picker/examples/demo.html) | 点击编辑，拖动色轮或用方向键微调滑杆。试试输入 #fa6 和无效色值。 | [说明](../../projects/droiddeck/components/color-picker/README.md) |
| [FocusGlideHost与glideBorder（4103）](../../projects/droiddeck/components/focus-host/examples/demo.html) | 鼠标移过卡片或按方向键切换焦点。按 Enter 选择，比较焦点与选中状态。 | [说明](../../projects/droiddeck/components/focus-host/README.md) |
| [LauncherLayout与AppScale（4104）](../../projects/droiddeck/components/launcher-layout/examples/demo.html) | 更改导航方向和界面比例，观察实际可用区域。双屏模式优先使用侧栏。 | [说明](../../projects/droiddeck/components/launcher-layout/README.md) |
| [LiftHero（4105）](../../projects/droiddeck/components/lift-hero/examples/demo.html) | 点击或向上拖动把手。试试慢拖、快速下甩和 Esc 返回。 | [说明](../../projects/droiddeck/components/lift-hero/README.md) |
| [PrimaryButton（4106）](../../projects/droiddeck/components/primary-button/examples/demo.html) | 悬停、按住再松开。切换尺寸，观察按钮记录的起始矩形。 | [说明](../../projects/droiddeck/components/primary-button/README.md) |
| [TabStrip与BumperKey（4107）](../../projects/droiddeck/components/tab-strip/examples/demo.html) | 使用 LB / RB 或左右方向键环绕选择。缩小窗口，查看选中项自动滚入视野。 | [说明](../../projects/droiddeck/components/tab-strip/README.md) |

## 动画

| 演示文件 | 如何操作 | 资料 |
|---|---|---|
| [主按钮按压与高亮光晕（4611）](../../projects/droiddeck/components/primary-button/examples/demo.html) | 悬停、按住再松开。切换尺寸，观察按钮记录的起始矩形。 | [说明](../../projects/droiddeck/animations/button-press/README.md) |
| [标签选中背景的先后缘弹性（4612）](../../projects/droiddeck/animations/chip-glide/preview/demo.html) | 点选不同标签，或快速切换方向。观察背景的两侧如何追赶。 | [说明](../../projects/droiddeck/animations/chip-glide/README.md) |
| [保留速度的焦点环追随（4613）](../../projects/droiddeck/components/focus-host/examples/demo.html) | 鼠标移过卡片或按方向键切换焦点。按 Enter 选择，比较焦点与选中状态。 | [说明](../../projects/droiddeck/animations/focus-glide/README.md) |
| [量化更新的动态RGB主题（4614）](../../projects/droiddeck/animations/inner-gamer/preview/demo.html) | 拖动速度滑杆或暂停主题色变化。 | [说明](../../projects/droiddeck/animations/inner-gamer/README.md) |
| [按钮四边扩张到启动场景（4615）](../../projects/droiddeck/animations/launch-flood/preview/demo.html) | 从按钮位置展开到整个模拟屏。四边首次覆盖后显示完成，重置可再次体验。 | [说明](../../projects/droiddeck/animations/launch-flood/README.md) |
| [场景升降面板与内容错峰（4616）](../../projects/droiddeck/components/lift-hero/examples/demo.html) | 点击或向上拖动把手。试试慢拖、快速下甩和 Esc 返回。 | [说明](../../projects/droiddeck/animations/lift-sheet/README.md) |
| [品牌形变旋转加载器（4617）](../../projects/droiddeck/animations/logo-throbber/preview/demo.html) | 暂停或继续旋转，观察转动、弯折和中心点的相位。 | [说明](../../projects/droiddeck/animations/logo-throbber/README.md) |
| [卡片至详情容器过渡（4618）](../../projects/droiddeck/components/card-detail-host/examples/demo.html) | 点击封面进入详情，再返回并立即打开另一张，检查内容是否被旧回调清除。 | [说明](../../projects/droiddeck/animations/page-flood/README.md) |
| [会话Activity上下交接（4619）](../../projects/droiddeck/animations/session-activity/preview/demo.html) | 切换进入和退出，观察整屏的垂直交接。 | [说明](../../projects/droiddeck/animations/session-activity/README.md) |
