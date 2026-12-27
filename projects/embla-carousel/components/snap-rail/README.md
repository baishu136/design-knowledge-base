# 吸附式轮播轨道（4201）

`embla-carousel.component.snap-rail` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4201) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

有限页卡、轮播导航

## 结构

裁切窗口 → 单条轨道 → 可测量子页，翻页按钮在外部

## 参数

水平居中，非循环。默认 duration 为 25，物理步频 60Hz。

## 交互状态

按下中断途中的导航，拖动后释放吸附。选中与停稳分开。焦点由 SlideFocus 协作，悬停与禁用外观由宿主决定。

## 输入、输出与状态

align、axis、duration、dragFree、loop。goToNext、goToPrev、goTo。监听 select、settle。

## 反馈与生命周期

导航调整目标索引。拖动提供位移，释放速度参与选择下一吸附点。

## 框架无关迁移

先适配测量与焦点，再接手势。将物理时钟与渲染帧率分开。

## 最小用法（说明性片段，未编译）

```
const api = EmblaCarousel(viewport, { loop: false })，然后调用 api.goToNext()。卸载调用 api.destroy()。
```

## 限制

不保留稳定页节点的虚拟长列表。

## 源码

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
