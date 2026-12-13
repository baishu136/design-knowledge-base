# Toast 非模态提示（6115）

`lilt.component.toast` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6115) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

短暂反馈保存或切换结果。

## 结构

带行内距的小字 Label → 非模态 Toast 层，画在焦点上方。

## 参数

底边距 4，计时 2 秒，溢出常滚动。

## 交互状态

没有悬停、按下、选中、禁用或焦点状态。重复调用请求关闭前一条。

## 输入、输出与状态

widget.Toast(text)，无返回值，lastToast 引用最近一条。

## 反馈与生命周期

从下方进入，在计时越过阈值时关闭。旧层退出与新层进入可重叠。

## 框架无关迁移

使用实例身份清理计时器，保留底层交互与辅助技术提示。

## 最小用法（说明性片段，未编译）

```
widget.Toast("Saved")
```

## 限制

长文可能来不及滚完，关键错误应可再次查看。

## 源码

- [`widget/dialog.go:66` — `Toast`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/dialog.go#L66)
- [`widget/dialog.go:79` — `toast.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/dialog.go#L79)
- [`ui/layers.go:95` — `layer.place`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L95)
- [`ui/layers.go:122` — `layer.away`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L122)
- [`ui/layers.go:196` — `layerStack.add`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L196)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
- [`ui/layers.go:226` — `layerStack.close`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L226)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
