# 实现原理

程序翻页每 1/60s 更新 v = (v + (目标−位置)/25) × 0.68，再累加到位置。显示位置在前后两步间插值。目标距显示位置小于 0.001px 且无按压和越界时可停稳。分析：独立步频减少刷新率改变对节奏的影响。

## 生命周期与快速触发

重复导航改写目标。instant 直接重置位置与速度。手势释放时原库按原始力与实际吸附距离的差异调整分母和摩擦。

## 框架无关行为

输入：调用 goToNext 或释放有效滑动

状态从 `{"x": "当前轨道位置", "v": "当前速度"}` 到 `{"x": "目标吸附点", "v": "停稳后停止帧循环"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：速度超过 0.1px/ms 且采样未过期才形成甩动。默认吸附模式鼠标乘 300、触摸乘 400，切页力阈值为视口 20% 限制在 50 至 225px。

## 无障碍

未在所查求解路径发现自动减少动态分支。goTo 支持 instant。示例在减少动态时直接定位，并提供方向键与按钮。

## 性能（静态分析，无 FPS 或内存实测）

平移通常不需逐帧重排。大量高分辨率页面可能增加纹理成本。后台恢复时避免补算过多历史步。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`packages/embla-carousel/src/components/EmblaCarousel.ts:188` — `EmblaCarousel.function goTo(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/EmblaCarousel.ts#L188)
- [`packages/embla-carousel/src/components/Options.ts:45` — `Options.export const defaultOptions`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/Options.ts#L45)
- [`packages/embla-carousel/src/components/ScrollBody.ts:31` — `ScrollBody.function seek(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollBody.ts#L31)
- [`packages/embla-carousel/src/components/ScrollBody.ts:58` — `ScrollBody.function settled(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollBody.ts#L58)
- [`packages/embla-carousel/src/components/Animations.ts:22` — `Animations.const fixedTimeStep`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/Animations.ts#L22)
- [`packages/embla-carousel/src/components/Engine.ts:166` — `Engine.const friction =`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/Engine.ts#L166)
- [`packages/embla-carousel/src/components/ScrollAnimator.ts:24` — `ScrollAnimator.function render(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollAnimator.ts#L24)
- [`packages/embla-carousel/src/components/DragHandler.ts:53` — `DragHandler.const goToNextThreshold`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragHandler.ts#L53)
- [`packages/embla-carousel/src/components/DragTracker.ts:16` — `DragTracker.const logInterval`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragTracker.ts#L16)
- [`packages/embla-carousel/src/components/DragHandler.ts:190` — `DragHandler.function up(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragHandler.ts#L190)
- [`packages/embla-carousel/src/components/utils.ts:53` — `utils.function factorAbs`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/utils.ts#L53)
