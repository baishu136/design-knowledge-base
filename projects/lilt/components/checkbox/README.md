# CheckBox 复选行（6102）

`lilt.component.checkbox` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6102) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

一个独立开关。

## 结构

ListItem → 方框 mark。

## 参数

标记边长 9，圆角 2，方心边长 2×fill−1。

## 交互状态

checked 初值直接落位，释放先切换，异常恢复旧布尔值。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

Checked、SetChecked、OnChange(bool,bool) 后接 OnClick，前一个失败则短路。

## 反馈与生命周期

Bouncy 控制中心方块，错误时同时回滚与横抖。

## 框架无关迁移

将聚焦、业务勾选和写回中分开。

## 最小用法（说明性片段，未编译）

```
widget.NewCheckBox("Wi-Fi", true, widget.OnChange(func(old, next bool) {}))
```

## 限制

互斥值应使用 RadioGroup。

## 源码

- [`widget/toggle.go:67` — `NewCheckBox`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L67)
- [`widget/toggle.go:41` — `mark.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L41)
- [`widget/list.go:44` — `NewListItem`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L44)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`widget/control.go:171` — `shake`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L171)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
