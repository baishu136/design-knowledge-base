# Radio 单选行与 RadioGroup（6112）

`lilt.component.radio` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6112) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

多行中选一个持久值。

## 结构

每行继承 ListItem，RadioGroup 保存索引与成员。

## 参数

9×9 圆框，中心实心圆半径 fill−1。

## 交互状态

选中索引决定初态。组忙时拒绝新选，出错恢复旧索引。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

NewRadioGroup(selected)、NewRadio、Select、组 OnChange(int,int) 与行 OnClick。

## 反馈与生命周期

组先改所有 mark，触发行执行回调。重选同一索引时跳过 change，仍可能 click。

## 框架无关迁移

把互斥锁和选中值放在组，加载反馈放到被操作行。

## 最小用法（说明性片段，未编译）

```
g := widget.NewRadioGroup(0)
widget.NewRadio(g, "Low")
widget.NewRadio(g, "High")
```

## 限制

动态排序前保存稳定 ID，源索引按注册顺序分配。

## 源码

- [`widget/toggle.go:139` — `NewRadio`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L139)
- [`widget/toggle.go:155` — `Radio.choose`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L155)
- [`widget/toggle.go:41` — `mark.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L41)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`widget/list.go:44` — `NewListItem`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L44)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
