# Drawer 四边抽屉（6106）

`lilt.component.drawer` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6106) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

以屏边承载次级任务。

## 结构

纵向 Flex，按需添加弱色小标题。

## 参数

贴边一侧内距为零，其他边沿用 PanelPadding。可见圆角为 2×Dp(Radius)。

## 交互状态

打开接管模态焦点，Back 可预移，退出先恢复下层输入。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

NewDrawer(edge,title)、Open、Close、TitleHeight。

## 反馈与生命周期

底顶占满宽，左右占满高。离场方向由 edge 决定。

## 框架无关迁移

先测内容得到离屏距离，渲染结束再卸载。

## 最小用法（说明性片段，未编译）

```
d := widget.NewDrawer(widget.Bottom,"Mode")
ui.Add(d, widget.NewButton("OK"))
d.Open()
```

## 限制

未见交互式拖拽停靠点，不宜当作可任意半展开的 sheet。

## 源码

- [`widget/drawer.go:27` — `NewDrawer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/drawer.go#L27)
- [`ui/layers.go:95` — `layer.place`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L95)
- [`ui/layers.go:122` — `layer.away`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L122)
- [`ui/layers.go:196` — `layerStack.add`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L196)
- [`ui/layers.go:151` — `layer.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L151)
- [`ui/layers.go:291` — `layerStack.back`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L291)
- [`ui/layers.go:226` — `layerStack.close`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L226)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
