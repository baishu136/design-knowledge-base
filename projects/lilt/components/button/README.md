# Button 按钮与长按确认（6101）

`lilt.component.button` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6101) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

需要确认的设备命令或异步保存。

## 结构

裁剪 Box → 居中 Label，另画等待点与结果符号。

## 参数

前景描边，半径 3，内边距 6×2，进度精度 0.002。

## 交互状态

idle 可触发。Busy 拒绝重入。短成功直接复位，慢成功显示勾，失败显示叉并横抖。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

NewButton(text, opts…)。OnClick 回调可返回 error，SetHold 接受 time.Duration。

## 反馈与生命周期

普通确认在未取消的 Release 触发。长按每帧累加，达到 1 当帧触发一次。CursorShape 从左裁去已完成宽度。

## 框架无关迁移

将任务状态、按键是否仍按住和结果计时独立保存。取消输入不能撤销已启动的回调。

## 最小用法（说明性片段，未编译）

```
widget.NewButton("Save", widget.HoldToConfirm(time.Second), widget.OnClick(func() {}))
```

## 限制

不要为所有按钮硬编码长按时间，启用后应提供替代确认路径。

## 源码

- [`widget/button.go:48` — `NewButton`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L48)
- [`widget/button.go:130` — `Button.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L130)
- [`widget/button.go:105` — `Button.done`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L105)
- [`widget/button.go:163` — `Button.CursorShape`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L163)
- [`widget/options.go:60` — `HoldToConfirm`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/options.go#L60)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`widget/control.go:184` — `drawDots`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L184)
- [`widget/control.go:171` — `shake`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L171)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
