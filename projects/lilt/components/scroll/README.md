# Scroll 滚动视口（6113）

`lilt.component.scroll` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#6113) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

单轴或双轴浏览超出视口的内容。

## 结构

裁剪 Box → 单个内容节点 → 可选子项，上层绘制条。

## 参数

启用轴以 Unbounded 测量，默认 stagger 0.2，箭头步长 16。

## 交互状态

空闲、拖动捕获、越界、回弹。没有自身选中或禁用皮肤。

## 输入、输出与状态

NewScroll(content, axes)、SetStagger、SetScrollBar、ScrollPosition 与 Reveal。

## 反馈与生命周期

移动时内容和滑块 Jump，释放用末次位移外推。键盘会优先让邻近可见候选接焦。

## 框架无关迁移

保留有界位置与额外拉伸量，按主方向仲裁嵌套手势。

## 最小用法（说明性片段，未编译）

```
widget.NewScroll(widget.NewLabel("Wide log"), widget.ScrollHorizontal)
```

## 限制

基于最后两次采样的外推对采样率敏感，不能当作每秒速度。

## 源码

- [`widget/scroll.go:59` — `NewScroll`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L59)
- [`widget/scroll.go:334` — `Scroll.HandlePointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L334)
- [`widget/scroll.go:251` — `Scroll.ArrowScroll`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L251)
- [`widget/scroll.go:150` — `Scroll.wave`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L150)
- [`widget/scroll.go:401` — `thumb`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L401)
- [`anim/spring.go:51` — `RubberBand`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L51)
- [`ui/theme.go:35` — `CurrentTheme`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L35)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
