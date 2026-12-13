# overview

Lilt 用同一棵节点树承接硬件按键和桌面指针。上游 README 明说手感参考 osu!lazer 与 iOS。以下优先级是分析，适用于小屏菜单、设备参数和遥控器界面。

1. **先认出焦点。** 视线跟随唯一反色框，按下先收缩。持续的选中值另用点、方块或短横线表示。移动焦点不会代替确认。
2. **把空间留给值。** 标题吃掉剩余宽度。尾部既放值，也能暂借给等待反馈。只有文字溢出才需要移动。多项选择可下沉到抽屉。
3. **用轮廓承担层级。** 稠密正文区平铺，边框留给输入、按钮和浮层。在不能反色的设备保留强调色描边。圆角大小、字体档位可以按面板重选。
4. **按轨道选择数学模型。** README 的弹簧概括需结合源码理解。光标边缘使用指数趋近，长文字匀速前进，等待点使用正弦，回程或落位才常用二阶弹簧。

从[颜色](colors.md)、[字形](typography.md)、[间距](spacing.md)、[材质](materials.md)、[图标](icons.md)、[布局](layout.md)进入，跨框架前读[调度与性能](../architecture/overview.md)。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`README.md:21` — `简介`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/README.md#L21)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/cursor.go:153` — `Cursor.draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L153)
- [`ui/layers.go:151` — `layer.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L151)
- [`ui/input.go:160` — `inputManager.dispatch`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L160)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`widget/label.go:140` — `Label.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/label.go#L140)
- [`widget/control.go:184` — `drawDots`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L184)
