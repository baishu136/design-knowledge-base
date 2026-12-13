# Dialog 模态确认（6105）

`lilt.component.dialog` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6105) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

少量互斥动作与短提示。

## 结构

纵向 Flex → 居中标题 → 可选小字消息 → 等权按钮行。

## 参数

宽 Rel(1)，外框可用区各边留 4，间距 2。

## 交互状态

首个可聚焦项接焦。按钮成功关闭，失败保留弹层。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

NewDialog(title,message,buttons…)、Open、Close，构造器设置各按钮 after。

## 反馈与生命周期

从上缘进入，使用 Default。长消息 MarqueeAlways，Back 走层栈。

## 框架无关迁移

将业务结果与关闭动作绑定，恢复触发项焦点，退出节点不接收新操作。

## 最小用法（说明性片段，未编译）

```
widget.NewDialog("Apply?", "Audio", widget.NewButton("OK")).Open()
```

## 限制

慢任务成功可以在勾停留结束前关闭，重要结果另行持久显示。

## 源码

- [`widget/dialog.go:16` — `NewDialog`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/dialog.go#L16)
- [`ui/layers.go:95` — `layer.place`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L95)
- [`ui/layers.go:122` — `layer.away`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L122)
- [`ui/layers.go:196` — `layerStack.add`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L196)
- [`widget/button.go:48` — `NewButton`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L48)
- [`widget/button.go:105` — `Button.done`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L105)
- [`ui/layers.go:226` — `layerStack.close`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L226)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
