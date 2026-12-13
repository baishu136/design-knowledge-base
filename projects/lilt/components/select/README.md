# Select 底部选项列表（6114）

`lilt.component.select` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6114) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

主页面只显示当前值，进入二级界面单选。

## 结构

ListItem 尾部小字 → Bottom Drawer → List → RadioGroup。

## 参数

选项列表以屏高 80% 扣除标题和上内距为上限。

## 交互状态

越界索引显示空串。打开后若索引有效则聚焦当前项。焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。

## 输入、输出与状态

Selected、SetSelected、OnChange(int,int) 与 OnClick。

## 反馈与生命周期

选中即关闭抽屉并刷新尾值，随后执行回调，失败改回旧值并抖动主行。

## 框架无关迁移

在弹层之外保存提交快照与恢复焦点的入口。

## 最小用法（说明性片段，未编译）

```
widget.NewSelect("Mode", []string{"Eco","Fast"}, 0)
```

## 限制

多选或必须在弹层里改错的流程不适合即选即关。

## 源码

- [`widget/select.go:18` — `NewSelect`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/select.go#L18)
- [`widget/select.go:44` — `Select.open`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/select.go#L44)
- [`widget/drawer.go:27` — `NewDrawer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/drawer.go#L27)
- [`widget/toggle.go:139` — `NewRadio`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L139)
- [`widget/list.go:15` — `NewList`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L15)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
