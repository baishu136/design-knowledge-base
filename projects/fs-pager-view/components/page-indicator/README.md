# 只读分页指示器（3302）

`fs-pager-view.component.page-indicator` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3302) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

把宿主索引投射到点阵

## 结构

FSPageControl → contentView → 每页一个 CAShapeLayer。

## 参数

D=itemSpacing 为直径 6，G=interitemSpacing 为净距 6 pt。内容内缩默认零。图像优先，普通灰、选中白。

## 交互状态

默认页 0，可选单页隐藏。交互关闭，未定义悬停、按下、禁用或键盘焦点反馈。

## 输入、输出与状态

由宿主写 numberOfPages、currentPage、contentHorizontalAlignment 和状态外观，无点击翻页输出。

## 反馈与生命周期

创建指示层禁用隐式动作。左起点 0，右为 W−ND−(N−1)G，居中及 fill 为 W/2−floor(N/2)D−floor((N−1)/2)G。示例在拖动将结束时写目标页。

## 框架无关迁移

保留整数除法以对照偏差。若要几何居中，可改用总宽的一半并标注改编。给宿主暴露当前页语义。

## 最小用法（说明性片段，未编译）

```
dots.numberOfPages = 5 后在 pagerViewWillEndDragging 中设置 dots.currentPage = targetIndex。
```

## 限制

可点击导航或超长页码

## 源码

- [`Sources/FSPageControl.swift:32` — `itemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L32)
- [`Sources/FSPageControl.swift:40` — `interitemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L40)
- [`Sources/FSPageControl.swift:215` — `interaction`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L215)
- [`Sources/FSPageControl.swift:104` — `layoutSublayers`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L104)
- [`Sources/FSPageControl.swift:257` — `updateIndicatorAttributes`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L257)
- [`Sources/FSPageControl.swift:278` — `createIndicatorsIfNecessary`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L278)
- [`FSPageViewExample-Swift/FSPagerViewExample/PageControlExampleViewController.swift:232` — `pagerViewWillEndDragging`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/FSPageViewExample-Swift/FSPagerViewExample/PageControlExampleViewController.swift#L232)
