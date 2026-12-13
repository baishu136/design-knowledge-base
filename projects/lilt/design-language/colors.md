# colors

默认 CurrentTheme 是暗底亮字。Background 为黑，Foreground 与 Accent 都为白，Muted 是不透明的 128 灰。后三者分别服务正文与线条、不可反色设备上的焦点、占位与次要标题。Input 写入文字后从 Muted 切回 Foreground。未在默认主题中发现独立浅色表、自动明暗切换或成套成功和错误色。

对于采用 gfx.IsLit 的一位屏，3R+6G+B≥1280 时点亮，默认 Muted 恰好达到阈值。分析可知该路径上 Muted 与白字可能同样亮。

分析建议将角色分开映射。彩色屏替换 Accent 时同时检查反色路径，在单色屏用叉、勾和位置补足灰度损失。Panel 的背景色与正文同源，不能只依赖色差区分弹层。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`gfx/gfx.go:12` — `Black/White`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/gfx/gfx.go#L12)
- [`gfx/gfx.go:17` — `IsLit`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/gfx/gfx.go#L17)
- [`ui/cursor.go:153` — `Cursor.draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L153)
- [`widget/input.go:26` — `NewInput`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/input.go#L26)
- [`widget/drawer.go:27` — `NewDrawer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/drawer.go#L27)
- [`widget/dialog.go:16` — `NewDialog`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/dialog.go#L16)
