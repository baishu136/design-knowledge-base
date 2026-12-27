# overview

index.ts 处理格式与入口。lite.ts 执行更新前测量、修改分段、更新后测量和 WAAPI。styles.ts 注册 CSS 变量，continuous.ts 根据位权介入增量。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`packages/number-flow/src/index.ts:34` — `NumberFlow`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/index.ts#L34)
- [`packages/number-flow/src/lite.ts:70` — `NumberFlowLite.defaultProps`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L70)
- [`packages/number-flow/src/lite.ts:186` — `computedAnimated`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L186)
- [`packages/number-flow/src/lite.ts:634` — `Digit`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L634)
- [`packages/number-flow/src/lite.ts:731` — `Digit.getDelta`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L731)
- [`packages/number-flow/src/lite.ts:335` — `Num.didUpdate`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L335)
- [`packages/number-flow/src/lite.ts:550` — `AnimatePresence`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L550)
- [`packages/number-flow/src/plugins/continuous.ts:31` — `getDelta`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/plugins/continuous.ts#L31)
- [`packages/number-flow/src/styles.ts:72` — `halfMaskHeight`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/styles.ts#L72)
- [`packages/number-flow/src/styles.ts:100` — `--scale-x`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/styles.ts#L100)
