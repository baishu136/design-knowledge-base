# overview

拖动开始取消自动定时，结束再启动。自动距离在 |vx|≥0.3 时给预计页偏置 ±0.35 再舍入。固定距离快速滑动按当前页向前上取整或向后下取整，再加有符号的额外页数。慢速按预计位置舍入。纵向变换虽然存在，吸附辅助逻辑仍引用 x 分量，竖滑需实机验证。示例在将结束拖动时把目标索引传给页点，可能早于停稳。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Sources/FSPagerViewCell.swift:25` — `textLabel`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerViewCell.swift#L25)
- [`Sources/FSPagerViewCell.swift:21` — `text background`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerViewCell.swift#L21)
- [`Sources/FSPagerViewCell.swift:124` — `layoutSubviews`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerViewCell.swift#L124)
- [`Sources/FSPagerViewCell.swift:51` — `selectionColor`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerViewCell.swift#L51)
- [`Sources/FSPagerViewCell.swift:104` — `contentView.layer.shadow`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerViewCell.swift#L104)
- [`Sources/FSPageControl.swift:32` — `itemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L32)
- [`Sources/FSPageControl.swift:40` — `interitemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L40)
- [`Sources/FSPageControl.swift:104` — `layoutSublayers`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L104)
- [`Sources/FSPageControl.swift:257` — `updateIndicatorAttributes`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L257)
- [`Sources/FSPageControl.swift:215` — `interaction`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L215)
- [`Sources/FSPageControl.swift:278` — `createIndicatorsIfNecessary`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageControl.swift#L278)
- [`FSPageViewExample-Swift/FSPagerViewExample/PageControlExampleViewController.swift:232` — `pagerViewWillEndDragging`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/FSPageViewExample-Swift/FSPagerViewExample/PageControlExampleViewController.swift#L232)
- [`Sources/FSPageViewTransformer.swift:29` — `minimumScale`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L29)
- [`Sources/FSPageViewTransformer.swift:30` — `minimumAlpha`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L30)
- [`Sources/FSPageViewTransformer.swift:238` — `proposedInteritemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L238)
- [`Sources/FSPageViewTransformer.swift:37` — `zoomOut floor`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L37)
- [`Sources/FSPageViewTransformer.swift:39` — `depth floor`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L39)
- [`Sources/FSPageViewTransformer.swift:171` — `coverFlow projection`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L171)
- [`Sources/FSPageViewTransformer.swift:187` — `ferrisWheel divisions`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewTransformer.swift#L187)
- [`FSPageViewExample-Swift/FSPagerViewExample/TransformerExampleViewController.swift:29` — `transformer sizes`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/FSPageViewExample-Swift/FSPagerViewExample/TransformerExampleViewController.swift#L29)
- [`Sources/FSPageViewLayout.swift:49` — `prepare`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L49)
- [`Sources/FSPageViewLayout.swift:106` — `shouldInvalidateLayout`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L106)
- [`Sources/FSPageViewLayout.swift:285` — `applyTransform`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L285)
- [`Sources/FSPageViewLayout.swift:160` — `targetContentOffset`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPageViewLayout.swift#L160)
- [`Sources/FSPagerView.swift:98` — `automaticSlidingInterval`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerView.swift#L98)
- [`Sources/FSPagerView.swift:109` — `interitemSpacing`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerView.swift#L109)
- [`Sources/FSPagerView.swift:134` — `decelerationDistance`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerView.swift#L134)
- [`Sources/FSPagerView.swift:407` — `scrollViewWillBeginDragging`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Sources/FSPagerView.swift#L407)
- [`FSPagerView.podspec:4` — `podspec`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/FSPagerView.podspec#L4)
- [`Package.swift:7` — `SwiftPM`](https://github.com/WenchaoD/FSPagerView/blob/f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48/Package.swift#L7)
