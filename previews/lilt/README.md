# Lilt · 交互预览

[全部项目](../README.md) · [离线打开](../index.html#lilt) · [项目知识库](../../projects/lilt/README.md)

点击名称进入 HTML 文件。下载后可在浏览器直接操作。右侧说明包含原实现、来源和验证范围。相同控件承载的不同动画按操作方式区分，独立演示只复现已注明的行为。

## 组件

| 演示文件 | 如何操作 | 资料 |
|---|---|---|
| [Button 按钮与长按确认（6101）](../../projects/lilt/components/button/examples/demo.html) | 按住 Save 或空格，观察白色区域退去。提前松开可以取消。 | [说明](../../projects/lilt/components/button/README.md) |
| [CheckBox 复选行（6102）](../../projects/lilt/components/checkbox/examples/demo.html) | 点按一行更改设置。开启模拟失败，观察旧值恢复与横向反馈。 | [说明](../../projects/lilt/components/checkbox/README.md) |
| [Chip 文字标记（6103）](../../projects/lilt/components/chip/examples/demo.html) | 点击标签只发出事件。用屏外按钮调用 SetOn，改变横线。 | [说明](../../projects/lilt/components/chip/README.md) |
| [Choice 横向单选（6104）](../../projects/lilt/components/choice/examples/demo.html) | 选择一个均衡模式。左右方向键移动焦点，空格确认。 | [说明](../../projects/lilt/components/choice/README.md) |
| [Dialog 模态确认（6105）](../../projects/lilt/components/dialog/examples/demo.html) | 点按 Apply，尝试成功和失败两条路径。失败时保留对话框。 按 Esc 返回。 | [说明](../../projects/lilt/components/dialog/README.md) |
| [Drawer 四边抽屉（6106）](../../projects/lilt/components/drawer/examples/demo.html) | 从屏外选择边缘，点按 Open。观察贴边一侧的轮廓与关闭方向。 按 Esc 返回。 | [说明](../../projects/lilt/components/drawer/README.md) |
| [Input 单行编辑（6107）](../../projects/lilt/components/input/examples/demo.html) | 输入短名称。在保存时继续输入，观察成功追报或失败回退。 | [说明](../../projects/lilt/components/input/README.md) |
| [SoftKeyboard 软键盘（6108）](../../projects/lilt/components/keyboard/examples/demo.html) | 打开键盘，试用 Shift、123、退格与 OK。确认前只改预览。 按 Esc 返回。 | [说明](../../projects/lilt/components/keyboard/README.md) |
| [Label 溢出文字（6109）](../../projects/lilt/components/label/examples/demo.html) | 让长标题获得焦点，等一秒观察滚动。切换短标题或移开焦点使其归位。 | [说明](../../projects/lilt/components/label/README.md) |
| [List 垂直菜单（6110）](../../projects/lilt/components/list/examples/demo.html) | 用 ↑ ↓ 或屏外按键换行，回车打开详情，Esc 返回。试试连续反向移动。 | [说明](../../projects/lilt/components/list/README.md) |
| [ListItem 设置行（6111）](../../projects/lilt/components/list-item/examples/demo.html) | 点按 Sync。比较快速完成和等待三点，或模拟一次失败。 | [说明](../../projects/lilt/components/list-item/README.md) |
| [Radio 单选行与 RadioGroup（6112）](../../projects/lilt/components/radio/examples/demo.html) | 点按一行更改设置。开启模拟失败，观察旧值恢复与横向反馈。 | [说明](../../projects/lilt/components/radio/README.md) |
| [Scroll 滚动视口（6113）](../../projects/lilt/components/scroll/examples/demo.html) | 在屏内上下拖动，到边缘继续拉。也能用方向键或屏外按钮滚动。 | [说明](../../projects/lilt/components/scroll/README.md) |
| [Select 底部选项列表（6114）](../../projects/lilt/components/select/examples/demo.html) | 打开 Mode 更换速度。选中后自动收起，再次打开会定位当前项。 按 Esc 返回。 | [说明](../../projects/lilt/components/select/README.md) |
| [Toast 非模态提示（6115）](../../projects/lilt/components/toast/examples/demo.html) | 连续按 Save 或 Copy。提示在底部替换，底层按钮保持可操作。 | [说明](../../projects/lilt/components/toast/README.md) |
| [Toggles 横向多选（6116）](../../projects/lilt/components/toggles/examples/demo.html) | 分别开关三个音效，查看位掩码如何变化。 | [说明](../../projects/lilt/components/toggles/README.md) |

## 动画

| 演示文件 | 如何操作 | 资料 |
|---|---|---|
| [Control 延迟等待与结果换位（6611）](../../projects/lilt/components/button/examples/demo.html) | 取消长按，开启模拟失败并点击 Save，等待结果换位。 | [说明](../../projects/lilt/animations/busy-result/README.md) |
| [Chip 居中弹性下划线（6612）](../../projects/lilt/components/choice/examples/demo.html) | 选择一个均衡模式。左右方向键移动焦点，空格确认。 | [说明](../../projects/lilt/animations/chip-fill/README.md) |
| [Cursor 四边反色焦点（6613）](../../projects/lilt/components/list/examples/demo.html) | 按 ↑ ↓ 快速反向，观察反色框的两条边。 | [说明](../../projects/lilt/animations/cursor-glide/README.md) |
| [Cursor 压缩、倾斜与跃迁（6614）](../../projects/lilt/components/button/examples/demo.html) | 按住 Save 再松开，观察焦点框被压缩。 | [说明](../../projects/lilt/animations/cursor-press/README.md) |
| [Dialog 上方落入（6615）](../../projects/lilt/components/dialog/examples/demo.html) | 点按 Apply，尝试成功和失败两条路径。失败时保留对话框。 按 Esc 返回。 | [说明](../../projects/lilt/animations/dialog-drop/README.md) |
| [Scroll 拖动、橡皮筋与外推（6616）](../../projects/lilt/components/scroll/examples/demo.html) | 在屏内上下拖动，到边缘继续拉。也能用方向键或屏外按钮滚动。 | [说明](../../projects/lilt/animations/drag-fling/README.md) |
| [Drawer 贴边滑入（6617）](../../projects/lilt/components/drawer/examples/demo.html) | 从屏外选择边缘，点按 Open。观察贴边一侧的轮廓与关闭方向。 按 Esc 返回。 | [说明](../../projects/lilt/animations/drawer-slide/README.md) |
| [Button 长按裁切确认（6618）](../../projects/lilt/components/button/examples/demo.html) | 按住 700 ms 或提前松开，比较提交和取消。 | [说明](../../projects/lilt/animations/hold-confirm/README.md) |
| [CheckBox 与 Radio 中心填充（6619）](../../projects/lilt/components/checkbox/examples/demo.html) | 点按一行更改设置。开启模拟失败，观察旧值恢复与横向反馈。 | [说明](../../projects/lilt/animations/mark-fill/README.md) |
| [Label 端点停留与弹性回读（6620）](../../projects/lilt/components/label/examples/demo.html) | 让长标题获得焦点，等一秒观察滚动。切换短标题或移开焦点使其归位。 | [说明](../../projects/lilt/animations/marquee/README.md) |
| [Push 页面视差与返回预移（6621）](../../projects/lilt/components/list/examples/demo.html) | 打开详情，按下 Esc 预移，松开返回。 | [说明](../../projects/lilt/animations/page-stack/README.md) |
| [Scroll 焦点距离错峰（6622）](../../projects/lilt/components/list/examples/demo.html) | 移动到第五行，观察列表各行到位的先后。 | [说明](../../projects/lilt/animations/scroll-wave/README.md) |
| [Toast 底部提示替换（6623）](../../projects/lilt/components/toast/examples/demo.html) | 连续按 Save 或 Copy。提示在底部替换，底层按钮保持可操作。 | [说明](../../projects/lilt/animations/toast-slide/README.md) |
