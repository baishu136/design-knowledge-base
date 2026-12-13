# Toggles 横向多选（6116）

`lilt.component.toggles` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6116) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

同一行组合多个独立选项。

## 结构

横向 Scroll → Chip 数组与共享 Control。

## 参数

行间距 2，错峰 0.15，用 uint32 表示选集。

## 交互状态

默认全关，忙时忽略新动作，允许零项或多项。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

Mask、SetMask、SetOn、OnChange(uint32,uint32)。

## 反馈与生命周期

每项对应位 1<<i，回调失败按旧掩码恢复全组。

## 框架无关迁移

给持久化位分配固定含义，在更新后核对掩码再提交。

## 最小用法（说明性片段，未编译）

```
t := widget.NewToggles([]string{"A","B","C"})
t.SetMask(5)
```

## 限制

超过 32 项无法靠这一掩码无损往返。

## 源码

- [`widget/chip.go:201` — `NewToggles`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L201)
- [`widget/chip.go:107` — `chipRow`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L107)
- [`widget/chip.go:90` — `Chip.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L90)
- [`widget/chip.go:132` — `report`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L132)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
