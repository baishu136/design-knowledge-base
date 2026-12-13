# Choice 横向单选（6104）

`lilt.component.choice` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6104) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

紧凑单行模式选择。

## 结构

横向 Scroll → Gap=2 的 Row → 一组 Chip。

## 参数

宽 Rel(1)，关闭滚动条，错峰 0.15。

## 交互状态

初始选中 Jump 到位。同值或忙时忽略新选择。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

Chosen、Choose、Chips、OnChange(int,int)。

## 反馈与生命周期

先改整组，目标 Chip 借用行的加载状态，失败撤销并抖动整排。

## 框架无关迁移

用单个索引派生每项视觉状态，保留独立键盘焦点。

## 最小用法（说明性片段，未编译）

```
widget.NewChoice([]string{"AM","FM"}, 1)
```

## 限制

Choose 本身不保证索引合法。

## 源码

- [`widget/chip.go:155` — `NewChoice`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L155)
- [`widget/chip.go:107` — `chipRow`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L107)
- [`widget/chip.go:132` — `report`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L132)
- [`widget/chip.go:90` — `Chip.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L90)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
