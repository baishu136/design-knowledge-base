# typography

常规字形取 notosans.Notosans12pt，小字取 proggy.TinySZ8pt7b。名称表示字体资源，不能据此写死 CSS 字号、字重或行高。Label 缓存物理字宽，除以 scale 参与测量，在内容框垂直居中后加 ascent 落基线。短文按 align 分配剩余宽，溢出改用裁剪与滚移。

gallery.FitFonts 是示例层选择。scale 至少 1.5、2.25、3.25 时分别用 FreeSans 常规/小字 12/9、18/12、24/18。低于 1.5 不主动改写。分析建议先测目标字符集的位图覆盖和行高，再定可见行数，尤其检查键盘预览尾部。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/geom.go:122` — `ScaleFor`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/geom.go#L122)
- [`examples/gallery/fonts.go:12` — `FitFonts`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/examples/gallery/fonts.go#L12)
- [`widget/label.go:52` — `NewLabel`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/label.go#L52)
- [`widget/label.go:140` — `Label.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/label.go#L140)
- [`widget/keyboard.go:40` — `SoftKeyboard.Open`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/keyboard.go#L40)
