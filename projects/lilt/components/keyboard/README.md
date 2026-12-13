# SoftKeyboard 软键盘（6108）

`lilt.component.keyboard` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6108) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

没有外接键盘时输入英文或符号。

## 结构

底部 sheet → 小字预览 → 字母层或数字符号层 → 功能行。

## 参数

行间距 1，预览内距 2×1、半径 2，层切换/空格/完成 grow 为 1.5/4/1.5。

## 交互状态

打开复制目标到 rune 缓冲。Shift 在下一个小写字母上消费，切层保留缓冲。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

Keyboard.Open 接收 ui.TextTarget，OK 写入 SetText 并 Pop，返回不提交。

## 反馈与生命周期

预览末尾增加下划线，溢出对齐末端。键本身在有效释放时生效。

## 框架无关迁移

让临时编辑状态归弹层所有，提交时只写一次目标。

## 最小用法（说明性片段，未编译）

```
widget.Keyboard.Open(widget.NewInput("Alias"))
```

## 限制

包级 Keyboard 持有单一目标。直接传 Input 会用 SetText，同用户编辑触发 report 的包装路径有别。

## 源码

- [`widget/keyboard.go:40` — `SoftKeyboard.Open`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/keyboard.go#L40)
- [`widget/keyboard.go:100` — `SoftKeyboard.press`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/keyboard.go#L100)
- [`widget/input.go:26` — `NewInput`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/input.go#L26)
- [`widget/drawer.go:27` — `NewDrawer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/drawer.go#L27)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
