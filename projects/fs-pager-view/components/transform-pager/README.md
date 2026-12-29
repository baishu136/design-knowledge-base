# 可拖动变换分页器（3301）

`fs-pager-view.component.transform-pager` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3301) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

图片画廊、内容推荐

## 结构

FSPagerView → UICollectionView → FSPagerViewCell，布局注入归一化页位置。

## 参数

默认横向，自动填满，间距 0，默认减速距离 1。标题内缩 8 pt，黑影半径 5 pt，未强制圆角。

## 交互状态

普通、按下高亮及选中，后两者使用覆盖层。未单列 hover、焦点或禁用配色。拖动/减速时持续更新变换。

## 输入、输出与状态

数据源提供数量与复用 cell，设置 itemSize、transformer、decelerationDistance，委托读取目标索引，scrollToItem 可程序定位。

## 反馈与生命周期

开始拖动停止定时器，结束再恢复。把可见卡中心到视口中心的有符号距离除以 S 后交给七组规格。

## 框架无关迁移

保持间距计算与位置分母一致。横向限定模式切竖屏时检查主轴，切模式先清旧矩阵。

## 最小用法（说明性片段，未编译）

```
已有数据源及已注册 cell 的 pager 上设置 pager.itemSize = CGSize(width: 220, height: 170)，再设置 pager.transformer = FSPagerViewTransformer(type: .coverFlow)。
```

## 限制

依赖纵向负间距或零步长的列表

## 源码

- [`Sources/FSPageViewLayout.swift:49` — `prepare`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L49)
- [`Sources/FSPageViewLayout.swift:285` — `applyTransform`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L285)
- [`FSPageViewExample-Swift/FSPagerViewExample/TransformerExampleViewController.swift:29` — `transformer sizes`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/FSPageViewExample-Swift/FSPagerViewExample/TransformerExampleViewController.swift#L29)
- [`Sources/FSPagerView.swift:98` — `automaticSlidingInterval`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerView.swift#L98)
- [`Sources/FSPagerView.swift:407` — `scrollViewWillBeginDragging`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerView.swift#L407)
- [`Sources/FSPageViewTransformer.swift:238` — `proposedInteritemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L238)
- [`Sources/FSPagerViewCell.swift:124` — `layoutSubviews`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerViewCell.swift#L124)
- [`Sources/FSPagerViewCell.swift:104` — `contentView.layer.shadow`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerViewCell.swift#L104)
- [`Sources/FSPagerViewCell.swift:51` — `selectionColor`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerViewCell.swift#L51)
- [`Sources/FSPageViewLayout.swift:160` — `targetContentOffset`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L160)
- [`Sources/FSPagerView.swift:134` — `decelerationDistance`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerView.swift#L134)
