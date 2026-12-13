# Label 溢出文字（6109）

`lilt.component.label` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6109) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

在狭窄区域内保留一行完整名称。

## 结构

叶节点测量字宽，裁剪至 ContentRect。

## 参数

基线按 ascent 修正，默认主字体与前景色，align 大于 0.5 从尾部显示。

## 交互状态

默认仅聚焦祖先下滚动，也可 Always。自身无按下、悬停、禁用或选中皮肤。

## 输入、输出与状态

SetText、SetFont、SetAlign、SetColor、SetMarquee，纯展示无提交事件。

## 反馈与生命周期

换文本重测并重新开始，失焦时回零。字宽不超过框时静止。

## 框架无关迁移

缓存字形度量，布局变化重新算行程。减少动态时允许用户手动查看全文。

## 最小用法（说明性片段，未编译）

```
widget.NewLabel("Track", widget.MarqueeMode(widget.MarqueeAlways))
```

## 限制

不适合多行段落。SetFont 会重测，不能假定它也重置阶段。

## 源码

- [`widget/label.go:52` — `NewLabel`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/label.go#L52)
- [`widget/label.go:140` — `Label.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/label.go#L140)
- [`ui/geom.go:122` — `ScaleFor`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/geom.go#L122)
- [`examples/gallery/fonts.go:12` — `FitFonts`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/examples/gallery/fonts.go#L12)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
