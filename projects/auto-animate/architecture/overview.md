# overview

autoAnimate 建立观察与控制器。animate 根据连接状态及坐标缓存分派 remain、add、remove。销毁时停止观察和计时。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`src/index.ts:1162` — `autoAnimate`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L1162)
- [`src/index.ts:569` — `options`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L569)
- [`src/index.ts:651` — `remain`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L651)
- [`src/index.ts:722` — `add`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L722)
- [`src/index.ts:909` — `remove`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L909)
- [`src/index.ts:529` — `getTransitionSizes`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L529)
- [`src/index.ts:461` — `animate`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L461)
- [`src/index.ts:770` — `cleanUp`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L770)
- [`src/index.ts:815` — `preserveRowLayout`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L815)
