# 实现原理

非循环下先检查当前位置和目标均越界。取边距除以半个视口，限制在 0.1 到 0.99。目标减去目标与当前位置之差乘该比率。分析：越远越难拉动，手势仍能继续。

## 生命周期与快速触发

松手且目标差小于视口 10% 时把目标夹回边界，恢复分母 25 与基础摩擦。新按压重获控制。

## 框架无关行为

输入：关闭循环并向外拖动首尾页

状态从 `{"position": "目标和当前位置均越过同一侧边缘时的典型情形"}` 到 `{"position": "最近合法边缘"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：移动中分母 0.75、摩擦 0.3。示例的拉动按钮模拟一次外拖输入，实际拖动也可操作。

## 无障碍

未在所查求解路径发现自动减少动态分支。goTo 支持 instant。示例在减少动态时直接定位，并提供方向键与按钮。

## 性能（静态分析，无 FPS 或内存实测）

用缓存的边界做标量运算。resize 需更新尺寸，避免在每次 pointermove 反复量布局。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`packages/embla-carousel/src/components/ScrollBounds.ts:21` — `ScrollBounds.const pullBackThreshold`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollBounds.ts#L21)
- [`packages/embla-carousel/src/components/DragHandler.ts:161` — `DragHandler.function move(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragHandler.ts#L161)
- [`packages/embla-carousel/src/components/DragHandler.ts:190` — `DragHandler.function up(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/DragHandler.ts#L190)
- [`packages/embla-carousel/src/components/ScrollBody.ts:31` — `ScrollBody.function seek(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollBody.ts#L31)
- [`packages/embla-carousel/src/components/Engine.ts:166` — `Engine.const friction =`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/Engine.ts#L166)
- [`packages/embla-carousel/src/components/ScrollAnimator.ts:24` — `ScrollAnimator.function render(`](https://github.com/davidjerleke/embla-carousel/blob/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd/packages/embla-carousel/src/components/ScrollAnimator.ts#L24)
