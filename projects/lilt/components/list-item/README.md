# ListItem 设置行（6111）

`lilt.component.list-item` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6111) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

标题与一个尾值共同触发操作。

## 结构

可聚焦横向 Flex → Grow=1 标题 + 可替换尾节点。

## 参数

行内距 4×1，间距 4，交叉居中并裁剪。

## 交互状态

空闲显示尾件，忙时拒绝重复激活，慢任务让位给三点。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

SetTrailing 移除旧尾件，OnClick 可报错，衍生控件优先用 activate。

## 反馈与生命周期

尾件 Snappy 向上离场，完成从下方回位。错误给行的 Bouncy 横向速度冲量。

## 框架无关迁移

为加载反馈预留固定端区并使用同一行作为命中区。

## 最小用法（说明性片段，未编译）

```
widget.NewListItem("Sync", widget.Trailing(widget.NewLabel("Off")))
```

## 限制

标题和尾部要独立操作时需另定焦点与事件归属。

## 源码

- [`widget/list.go:44` — `NewListItem`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L44)
- [`widget/list.go:100` — `ListItem.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L100)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`widget/control.go:184` — `drawDots`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L184)
- [`widget/control.go:171` — `shake`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L171)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
