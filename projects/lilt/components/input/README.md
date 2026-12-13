# Input 单行编辑（6107）

`lilt.component.input` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6107) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

接收字符设备或屏上输入法的短文本。

## 结构

带边框的 Box → 全宽 Label + 等待点。

## 参数

行内距 4×1，半径 3，空值用 Muted。

## 交互状态

空、编辑、忙、重报与失败还原。忙时仍可录入。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

SetText 同步 text 与 reported，用户编辑经 OnChange(string,string) 报告，OK 打开 ui.TextInput 或 Keyboard。

## 反馈与生命周期

成功后检查最新文本，失败恢复该轮 from。退格按 UTF-8 码点移除。

## 框架无关迁移

异步保存要区分视图缓冲和已报告值，产品需要保留新输入时另做失败合并。

## 最小用法（说明性片段，未编译）

```
widget.NewInput("Name", widget.OnChange(func(old, next string) {}))
```

## 限制

不等同于完整 IME 或按字素簇删除。

## 源码

- [`widget/input.go:26` — `NewInput`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/input.go#L26)
- [`widget/input.go:70` — `Input.report`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/input.go#L70)
- [`widget/keyboard.go:40` — `SoftKeyboard.Open`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/keyboard.go#L40)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`widget/control.go:184` — `drawDots`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L184)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
