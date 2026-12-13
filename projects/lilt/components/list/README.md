# List 垂直菜单（6110）

`lilt.component.list` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6110) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

用方向键浏览长于视口的菜单。

## 结构

List 内嵌纵向 Scroll，内容是 Column，可追加 ListItem。

## 参数

宽高 Rel(1)，右边距 3，其余为 0。

## 交互状态

本身不绘制悬停、按下、选中或禁用皮肤。行焦点触发显露。

## 输入、输出与状态

NewList、Column、ui.Add，子行负责 OnClick。

## 反馈与生命周期

Reveal 使用静止目标几何，容器先跳，内容子项用相反位移吸收变化，焦点条另行追踪。

## 框架无关迁移

区分滚动位置、行的暂时偏移与焦点矩形，避免求解器追逐自身的中间帧。

## 最小用法（说明性片段，未编译）

```
menu := widget.NewList()
ui.Add(menu.Column(), widget.NewListItem("Sound"))
```

## 限制

没有在此结构发现虚拟化，超长数据先验证测量和遍历成本。

## 源码

- [`widget/list.go:15` — `NewList`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L15)
- [`widget/list.go:44` — `NewListItem`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L44)
- [`widget/scroll.go:59` — `NewScroll`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L59)
- [`widget/scroll.go:150` — `Scroll.wave`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L150)
- [`widget/scroll.go:215` — `Scroll.Reveal`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L215)
- [`ui/focus.go:172` — `finder.better`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/focus.go#L172)
- [`ui/cursor.go:139` — `edgeSpring`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L139)
- [`ui/cursor.go:153` — `Cursor.draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L153)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
