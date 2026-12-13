# icons

Button.Draw 在中心附近用两段直线绘勾，横向最远到 ±4，叉的端点偏移 ±3。CheckBox 与 Radio 用 9×9 标记区的方形或圆形区分。等待点半径 1、中心间隔 5。软键盘用 ^、<、123、abc、OK 等文字键。

分析建议先确保单色低分辨率下的笔画连续，保留文字标签或外部可读状态。不能从这些局部绘制推导统一矢量图标库。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`widget/button.go:48` — `NewButton`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L48)
- [`widget/toggle.go:41` — `mark.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L41)
- [`widget/control.go:184` — `drawDots`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L184)
- [`widget/keyboard.go:100` — `SoftKeyboard.press`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/keyboard.go#L100)
