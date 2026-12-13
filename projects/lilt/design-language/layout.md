# layout

~~~text
root 物理尺寸 ÷ scale
 ├─ fullPage → Flex / Grid → List → Scroll 的 column → ListItem → Label + trailing
 ├─ Drawer / Dialog → panel inset → title / content / actions
 ├─ 全局 Cursor（单独绘制）
 └─ Toast（最后绘制）
~~~

这是组合示意。基准 128×64，scale 取 min(W/128,H/64)×zoom，非正时取 1。宽屏多出横向逻辑空间，竖屏多出纵向空间。检查的路径未定义手机式窗口断点或自动旋转重建。弹层先测内容，再按边缘或中心摆放，顶底抽屉横向占满，左右抽屉纵向占满。Dialog 与 Toast 的可用区各边留 4。

设置菜单可沿 Select.open 阅读。列表高度取 min(条数×行高, 0.8×屏高−标题高−面板上边距)，更多选项依靠滚动。页面进入时旧页左移，完全覆盖且静止后隐藏。退出恢复旧焦点。分析建议极小视口先校验扣减后的高度，长说明分屏，不要挤占确认区。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`ui/geom.go:101` — `BaseW/BaseH`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/geom.go#L101)
- [`ui/geom.go:122` — `ScaleFor`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/geom.go#L122)
- [`ui/app.go:49` — `boot`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L49)
- [`ui/layout.go:79` — `Arrange`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layout.go#L79)
- [`ui/flex.go:134` — `Flex.ArrangeChildren`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/flex.go#L134)
- [`ui/grid.go:41` — `Grid.columnWidths`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/grid.go#L41)
- [`ui/layers.go:95` — `layer.place`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L95)
- [`ui/layers.go:196` — `layerStack.add`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L196)
- [`ui/layers.go:226` — `layerStack.close`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L226)
- [`ui/layers.go:322` — `layerStack.update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L322)
- [`widget/select.go:18` — `NewSelect`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/select.go#L18)
- [`widget/select.go:44` — `Select.open`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/select.go#L44)
- [`widget/list.go:15` — `NewList`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L15)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
