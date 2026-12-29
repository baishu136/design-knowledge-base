# 实现原理

t 为归一时间，前半权重 2t²，后半 1−2(1−t)²。每个分量更新为当前值加权重乘剩余距离。源码重复读取上次结果和目标矩形，不能简单替换为固定起点 tween。渲染时才应用外扩和半径限制。分析：可以追踪变化中的目标，轨迹也受刷新率影响。

## 生命周期与快速触发

每帧检查 ownsTransition。结束后再核对所有权并补做错过的刷新。重定向应沿用当前显示框，取消旧步骤回调。

## 框架无关行为

输入：已开始的引导切换到另一个目标

状态从 `{"rect": "上帧激活框，缺省取旧元素可见框", "popover": "隐藏旧卡"}` 到 `{"rect": "当前目标可见框", "focus": "提交后同步"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

animate 可禁用切步。示例响应减少动态，直接提交目标并显示说明。

## 性能（静态分析，无 FPS 或内存实测）

每帧读取目标几何并更新 SVG。复杂宿主先批量读再写，避免同步布局。应测试滚动容器、窗口变化和高刷新率下的轨迹。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`packages/driver/src/tour/highlight.ts:117` — `transferHighlight`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/highlight.ts#L117)
- [`packages/driver/src/tour/highlight.ts:142` — `isHalfwayThrough`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/highlight.ts#L142)
- [`packages/driver/src/overlay/overlay.ts:23` — `transitionStage`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/overlay/overlay.ts#L23)
- [`packages/driver/src/overlay/stage.ts:38` — `stageCutout`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/overlay/stage.ts#L38)
- [`packages/driver/src/core/utils.ts:36` — `easeInOutQuad`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/core/utils.ts#L36)
- [`packages/driver/src/core/context.ts:90` — `defaults`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/core/context.ts#L90)
- [`packages/driver/src/styles/driver.css:47` — `animate-fade-in`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/driver.css#L47)
