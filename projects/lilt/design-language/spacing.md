# spacing

默认行内左右 4、上下 1。按钮左右 6、上下 2。弹层框内四边 2。主题 Gap=2，ListItem 的标题与尾件另设 4，List 为滚动条右留 3。Chip 的下方比上方多出 2 给标记。上述单位均为逻辑像素。

Flex 的主轴与交叉轴按方向交换，Grid 支持 Fixed 与 Fr。物理宽度取 round(right×scale)−round(left×scale)，高度同理。分析建议对共享边界取整，避免相邻单元独立四舍五入留下细缝。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/geom.go:122` — `ScaleFor`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/geom.go#L122)
- [`ui/geom.go:31` — `Rect.Pixels`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/geom.go#L31)
- [`ui/flex.go:134` — `Flex.ArrangeChildren`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/flex.go#L134)
- [`ui/grid.go:41` — `Grid.columnWidths`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/grid.go#L41)
- [`widget/list.go:15` — `NewList`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L15)
- [`widget/list.go:44` — `NewListItem`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L44)
- [`widget/chip.go:39` — `NewChip`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L39)
