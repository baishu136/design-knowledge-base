# overview

EmblaCarousel.goTo → ScrollTo → ScrollBody。ScrollAnimator 先更新边界和模拟位置，再插值提交 Translate。select 和 settle 分属选中与停稳两个时点。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`packages/embla-carousel/src/components/Options.ts:45` — `Options.export const defaultOptions`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/Options.ts#L45)
- [`packages/embla-carousel/src/components/EmblaCarousel.ts:188` — `EmblaCarousel.function goTo(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/EmblaCarousel.ts#L188)
- [`packages/embla-carousel/src/components/DragHandler.ts:53` — `DragHandler.const goToNextThreshold`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragHandler.ts#L53)
- [`packages/embla-carousel/src/components/DragHandler.ts:161` — `DragHandler.function move(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragHandler.ts#L161)
- [`packages/embla-carousel/src/components/DragHandler.ts:190` — `DragHandler.function up(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragHandler.ts#L190)
- [`packages/embla-carousel/src/components/DragTracker.ts:16` — `DragTracker.const logInterval`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragTracker.ts#L16)
- [`packages/embla-carousel/src/components/ScrollBody.ts:31` — `ScrollBody.function seek(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollBody.ts#L31)
- [`packages/embla-carousel/src/components/ScrollBody.ts:58` — `ScrollBody.function settled(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollBody.ts#L58)
- [`packages/embla-carousel/src/components/ScrollBounds.ts:21` — `ScrollBounds.const pullBackThreshold`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollBounds.ts#L21)
- [`packages/embla-carousel/src/components/Animations.ts:22` — `Animations.const fixedTimeStep`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/Animations.ts#L22)
- [`packages/embla-carousel/src/components/ScrollAnimator.ts:24` — `ScrollAnimator.function render(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollAnimator.ts#L24)
- [`packages/embla-carousel/src/components/Engine.ts:166` — `Engine.const friction =`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/Engine.ts#L166)
- [`packages/embla-carousel/src/components/Translate.ts:22` — `Translate.return `translate3d`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/Translate.ts#L22)
- [`packages/embla-carousel/src/components/ScrollTo.ts:48` — `ScrollTo.createEvent('select'`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollTo.ts#L48)
- [`packages/embla-carousel/src/components/SlideFocus.ts:13` — `SlideFocus.export function SlideFocus(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/SlideFocus.ts#L13)
