# lilt

面向微控制器与桌面模拟器的 Go GUI 框架。以 128×64 为逻辑基准，位图字形、单个反色焦点框与可重定向的弹簧共同表达导航和操作结果。

分析版本：v0.2.0 / main / `3dbdc3fa38260fbc0f96e63da114f181bd12f072`。126 个文本源文件参与全仓候选扫描；1413 条词法命中不等于 1413 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#lilt) · [本项目预览清单](../../previews/lilt/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [Button 按钮与长按确认（6101）](components/button/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6101) · [HTML 演示](components/button/examples/demo.html)
- [ListItem 设置行（6111）](components/list-item/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6111) · [HTML 演示](components/list-item/examples/demo.html)
- [List 垂直菜单（6110）](components/list/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6110) · [HTML 演示](components/list/examples/demo.html)
- [Scroll 滚动视口（6113）](components/scroll/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6113) · [HTML 演示](components/scroll/examples/demo.html)
- [Label 溢出文字（6109）](components/label/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6109) · [HTML 演示](components/label/examples/demo.html)
- [CheckBox 复选行（6102）](components/checkbox/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6102) · [HTML 演示](components/checkbox/examples/demo.html)
- [Radio 单选行与 RadioGroup（6112）](components/radio/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6112) · [HTML 演示](components/radio/examples/demo.html)
- [Select 底部选项列表（6114）](components/select/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6114) · [HTML 演示](components/select/examples/demo.html)
- [Chip 文字标记（6103）](components/chip/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6103) · [HTML 演示](components/chip/examples/demo.html)
- [Choice 横向单选（6104）](components/choice/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6104) · [HTML 演示](components/choice/examples/demo.html)
- [Toggles 横向多选（6116）](components/toggles/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6116) · [HTML 演示](components/toggles/examples/demo.html)
- [Input 单行编辑（6107）](components/input/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6107) · [HTML 演示](components/input/examples/demo.html)
- [SoftKeyboard 软键盘（6108）](components/keyboard/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6108) · [HTML 演示](components/keyboard/examples/demo.html)
- [Drawer 四边抽屉（6106）](components/drawer/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6106) · [HTML 演示](components/drawer/examples/demo.html)
- [Dialog 模态确认（6105）](components/dialog/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6105) · [HTML 演示](components/dialog/examples/demo.html)
- [Toast 非模态提示（6115）](components/toast/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6115) · [HTML 演示](components/toast/examples/demo.html)

## 动画

- [Cursor 四边反色焦点（6613）](animations/cursor-glide/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6613) · [HTML 演示](components/list/examples/demo.html)
- [Cursor 压缩、倾斜与跃迁（6614）](animations/cursor-press/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6614) · [HTML 演示](components/button/examples/demo.html)
- [Button 长按裁切确认（6618）](animations/hold-confirm/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6618) · [HTML 演示](components/button/examples/demo.html)
- [Control 延迟等待与结果换位（6611）](animations/busy-result/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6611) · [HTML 演示](components/button/examples/demo.html)
- [Scroll 焦点距离错峰（6622）](animations/scroll-wave/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6622) · [HTML 演示](components/list/examples/demo.html)
- [Scroll 拖动、橡皮筋与外推（6616）](animations/drag-fling/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6616) · [HTML 演示](components/scroll/examples/demo.html)
- [Label 端点停留与弹性回读（6620）](animations/marquee/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6620) · [HTML 演示](components/label/examples/demo.html)
- [CheckBox 与 Radio 中心填充（6619）](animations/mark-fill/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6619) · [HTML 演示](components/checkbox/examples/demo.html)
- [Chip 居中弹性下划线（6612）](animations/chip-fill/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6612) · [HTML 演示](components/choice/examples/demo.html)
- [Push 页面视差与返回预移（6621）](animations/page-stack/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6621) · [HTML 演示](components/list/examples/demo.html)
- [Drawer 贴边滑入（6617）](animations/drawer-slide/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6617) · [HTML 演示](components/drawer/examples/demo.html)
- [Dialog 上方落入（6615）](animations/dialog-drop/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6615) · [HTML 演示](components/dialog/examples/demo.html)
- [Toast 底部提示替换（6623）](animations/toast-slide/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6623) · [HTML 演示](components/toast/examples/demo.html)
- [跨层焦点起跳与落地压缩（6624）](animations/cursor-leap/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6624) · [HTML 演示](animations/cursor-leap/preview/demo.html)

## 完成边界

选取 main 的 v0.2.0，扫描时默认分支 dev 只多出 README 变化，见[获取记录](references/acquisition.json)。覆盖 widget 层 16 个控件或组合、焦点、层栈和数值求解。RadioGroup 随 Radio 说明，Control 是行为基类。未运行上游、未测设备性能。HTML 均为独立行为演示，具体差异与测试范围见各自 example.json。
