# Chip 文字标记（6103）

`lilt.component.chip` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6103) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

在短标签下标出持久状态。

## 结构

可聚焦 Box → Label + 居中短横线。

## 参数

左右 3、上 1、下 3，横线高 2。

## 交互状态

默认 off，SetOn 才改状态，单独点击不会自动翻转。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

On、SetOn、OnClick，组合场景还会调用内部 pick。

## 反馈与生命周期

选中值驱动 fill，等待点会暂时代替横线。

## 框架无关迁移

把受控状态与点击事件分离，在外部明确决定是否切换。

## 最小用法（说明性片段，未编译）

```
c := widget.NewChip("Air")
c.SetOn(true)
```

## 限制

不要把裸 Chip 绑定为自动切换控件。

## 源码

- [`widget/chip.go:39` — `NewChip`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L39)
- [`widget/chip.go:90` — `Chip.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L90)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
