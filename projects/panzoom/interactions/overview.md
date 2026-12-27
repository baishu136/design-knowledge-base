# overview

默认 touchAction 为 none。普通拖动和双指缩放共享指针集合，pinchAndPan 默认关闭。滚轮监听由宿主绑定，需限制拦截范围并负责解绑。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`src/panzoom.ts:30` — `defaultOptions`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L30)
- [`src/panzoom.ts:60` — `Panzoom`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L60)
- [`src/panzoom.ts:288` — `pan`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L288)
- [`src/panzoom.ts:305` — `zoom`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L305)
- [`src/panzoom.ts:95` — `origin`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L95)
- [`src/css.ts:97` — `setTransform`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/css.ts#L97)
- [`src/css.ts:75` — `setTransition`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/css.ts#L75)
- [`src/panzoom.ts:347` — `zoomToPoint`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L347)
- [`src/panzoom.ts:407` — `zoomWithWheel`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L407)
- [`src/panzoom.ts:334` — `zoomInOut`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L334)
- [`src/panzoom.ts:422` — `reset`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L422)
- [`src/panzoom.ts:149` — `setTransformWithEvent`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L149)
- [`src/panzoom.ts:461` — `handleMove`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L461)
- [`src/panzoom.ts:535` — `destroy`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L535)
