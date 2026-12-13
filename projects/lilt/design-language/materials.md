# materials

弹层通过 FillRoundRect 与 StrokeRoundRect 分两步绘制。普通半径 Dp(3)，抽屉先取整再翻倍，贴屏边向外延伸半径加一个物理像素，把该侧圆弧移出屏幕。焦点半径受宽高的一半限制。画布把圆角拆成行跨度，反色能力可选。

这些轨道未见实时模糊、半透明遮罩或投影。分析建议保留清晰的实心遮挡和轮廓。网页 difference 混合只能近似反色，在复杂底图上需另测对比度。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`ui/layers.go:151` — `layer.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L151)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`gfx/canvas.go:102` — `Canvas.roundSpans`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/gfx/canvas.go#L102)
- [`ui/cursor.go:153` — `Cursor.draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L153)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
