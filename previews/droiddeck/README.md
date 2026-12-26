# DroidDeck · 交互预览

[全部项目](../README.md) · [在线体验](https://baishu136.github.io/design-knowledge-base/previews/#droiddeck) · [离线打开](../index.html#droiddeck) · [项目知识库](../../projects/droiddeck/README.md)

点击名称或动图即可在线操作。GIF 录自本库独立 Web 演示，经过采样和停帧，不能用于判断原生时长。右侧提供说明及本地文件。

## 组件

| 在线体验 | 如何操作 | 资料 |
|---|---|---|
| [CardDetailHost（4101）](https://baishu136.github.io/design-knowledge-base/previews/#4101) | 点击封面进入详情，再返回并立即打开另一张，检查内容是否被旧回调清除。 | [说明](../../projects/droiddeck/components/card-detail-host/README.md) · [文件](../../projects/droiddeck/components/card-detail-host/examples/demo.html) |
| [ColorPickerDialog（4102）](https://baishu136.github.io/design-knowledge-base/previews/#4102) | 点击编辑，拖动色轮或用方向键微调滑杆。试试输入 #fa6 和无效色值。 | [说明](../../projects/droiddeck/components/color-picker/README.md) · [文件](../../projects/droiddeck/components/color-picker/examples/demo.html) |
| [FocusGlideHost与glideBorder（4103）](https://baishu136.github.io/design-knowledge-base/previews/#4103) | 鼠标移过卡片或按方向键切换焦点。按 Enter 选择，比较焦点与选中状态。 | [说明](../../projects/droiddeck/components/focus-host/README.md) · [文件](../../projects/droiddeck/components/focus-host/examples/demo.html) |
| [LauncherLayout与AppScale（4104）](https://baishu136.github.io/design-knowledge-base/previews/#4104) | 更改导航方向和界面比例，观察实际可用区域。双屏模式优先使用侧栏。 | [说明](../../projects/droiddeck/components/launcher-layout/README.md) · [文件](../../projects/droiddeck/components/launcher-layout/examples/demo.html) |
| [LiftHero（4105）](https://baishu136.github.io/design-knowledge-base/previews/#4105) | 点击或向上拖动把手。试试慢拖、快速下甩和 Esc 返回。 | [说明](../../projects/droiddeck/components/lift-hero/README.md) · [文件](../../projects/droiddeck/components/lift-hero/examples/demo.html) |
| [PrimaryButton（4106）](https://baishu136.github.io/design-knowledge-base/previews/#4106) | 悬停、按住再松开。切换尺寸，观察按钮记录的起始矩形。 | [说明](../../projects/droiddeck/components/primary-button/README.md) · [文件](../../projects/droiddeck/components/primary-button/examples/demo.html) |
| [TabStrip与BumperKey（4107）](https://baishu136.github.io/design-knowledge-base/previews/#4107) | 使用 LB / RB 或左右方向键环绕选择。缩小窗口，查看选中项自动滚入视野。 | [说明](../../projects/droiddeck/components/tab-strip/README.md) · [文件](../../projects/droiddeck/components/tab-strip/examples/demo.html) |

## 动画

| 动图预览 | 在线体验与操作 | 资料 |
|---|---|---|
| [![主按钮按压与高亮光晕（4611） 的独立 Web 演示](4611.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4611) | [主按钮按压与高亮光晕（4611）](https://baishu136.github.io/design-knowledge-base/previews/#4611)<br>悬停、按住再松开。切换尺寸，观察按钮记录的起始矩形。 | [说明](../../projects/droiddeck/animations/button-press/README.md) · [文件](../../projects/droiddeck/components/primary-button/examples/demo.html) |
| [![标签选中背景的先后缘弹性（4612） 的独立 Web 演示](4612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4612) | [标签选中背景的先后缘弹性（4612）](https://baishu136.github.io/design-knowledge-base/previews/#4612)<br>点选不同标签，或快速切换方向。观察背景的两侧如何追赶。 | [说明](../../projects/droiddeck/animations/chip-glide/README.md) · [文件](../../projects/droiddeck/animations/chip-glide/preview/demo.html) |
| [![保留速度的焦点环追随（4613） 的独立 Web 演示](4613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4613) | [保留速度的焦点环追随（4613）](https://baishu136.github.io/design-knowledge-base/previews/#4613)<br>鼠标移过卡片或按方向键切换焦点。按 Enter 选择，比较焦点与选中状态。 | [说明](../../projects/droiddeck/animations/focus-glide/README.md) · [文件](../../projects/droiddeck/components/focus-host/examples/demo.html) |
| [![量化更新的动态RGB主题（4614） 的独立 Web 演示](4614.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4614) | [量化更新的动态RGB主题（4614）](https://baishu136.github.io/design-knowledge-base/previews/#4614)<br>拖动速度滑杆或暂停主题色变化，观察 3° 量化步进与 60° 伴生渐变在 WebGL2 流光表面的同步响应。 | [说明](../../projects/droiddeck/animations/inner-gamer/README.md) · [文件](../../projects/droiddeck/animations/inner-gamer/preview/demo.html) |
| [![按钮四边扩张到启动场景（4615） 的独立 Web 演示](4615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4615) | [按钮四边扩张到启动场景（4615）](https://baishu136.github.io/design-knowledge-base/previews/#4615)<br>从按钮位置展开到整个模拟屏。四边首次覆盖后显示完成，重置可再次体验。 | [说明](../../projects/droiddeck/animations/launch-flood/README.md) · [文件](../../projects/droiddeck/animations/launch-flood/preview/demo.html) |
| [![场景升降面板与内容错峰（4616） 的独立 Web 演示](4616.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4616) | [场景升降面板与内容错峰（4616）](https://baishu136.github.io/design-knowledge-base/previews/#4616)<br>点击或向上拖动把手。试试慢拖、快速下甩和 Esc 返回。 | [说明](../../projects/droiddeck/animations/lift-sheet/README.md) · [文件](../../projects/droiddeck/components/lift-hero/examples/demo.html) |
| [![品牌形变旋转加载器（4617） 的独立 Web 演示](4617.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4617) | [品牌形变旋转加载器（4617）](https://baishu136.github.io/design-knowledge-base/previews/#4617)<br>暂停或继续旋转，观察转动、弯折和中心点的相位。 | [说明](../../projects/droiddeck/animations/logo-throbber/README.md) · [文件](../../projects/droiddeck/animations/logo-throbber/preview/demo.html) |
| [![卡片至详情容器过渡（4618） 的独立 Web 演示](4618.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4618) | [卡片至详情容器过渡（4618）](https://baishu136.github.io/design-knowledge-base/previews/#4618)<br>点击封面进入详情，再返回并立即打开另一张，检查内容是否被旧回调清除。 | [说明](../../projects/droiddeck/animations/page-flood/README.md) · [文件](../../projects/droiddeck/components/card-detail-host/examples/demo.html) |
| [![会话Activity上下交接（4619） 的独立 Web 演示](4619.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4619) | [会话Activity上下交接（4619）](https://baishu136.github.io/design-knowledge-base/previews/#4619)<br>切换进入和退出，观察整屏的垂直交接。 | [说明](../../projects/droiddeck/animations/session-activity/README.md) · [文件](../../projects/droiddeck/animations/session-activity/preview/demo.html) |
| [![胶囊按钮延展为阶梯菜单（4620） 的独立 Web 演示](4620.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4620) | [胶囊按钮延展为阶梯菜单（4620）](https://baishu136.github.io/design-knowledge-base/previews/#4620)<br>点击右上角的选项，观察胶囊下沿连成菜单。可快速反向或按 Esc 关闭。 | [说明](../../projects/droiddeck/animations/step-out/README.md) · [文件](../../projects/droiddeck/animations/step-out/preview/demo.html) |
