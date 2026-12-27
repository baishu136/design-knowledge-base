# 实现原理

外层按 1+dWidth/width 缩放，内部以倒数补偿，dx 归零。透明度在另一条较短轨道上累加。分析：用像素宽差而非固定倍率便于中断。浏览器示例逐列测量水平差，独立淡入新符号。

## 生命周期与快速触发

先测量再发起动画。原组件独立跟踪字符在场状态，快速折返需避免旧字形结束事件移除新值。

## 框架无关行为

输入：格式化后的数字宽度或符号发生变化

状态从 `{"dx": "旧左边−新左边", "dWidth": "旧宽−新宽"}` 到 `{"dx": 0, "dWidth": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

默认 respectMotionPreference 开启。动画能力、可见性、文档状态任一不满足时走静态路径。

## 性能（静态分析，无 FPS 或内存实测）

边界读取可能强制同步布局。批处理多组数字的读写，避免给整页字符都常驻 will-change。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`packages/number-flow/src/lite.ts:335` — `Num.didUpdate`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L335)
- [`packages/number-flow/src/lite.ts:550` — `AnimatePresence`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L550)
- [`packages/number-flow/src/styles.ts:100` — `--scale-x`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/styles.ts#L100)
- [`packages/number-flow/src/styles.ts:72` — `halfMaskHeight`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/styles.ts#L72)
- [`packages/number-flow/src/lite.ts:70` — `NumberFlowLite.defaultProps`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L70)
- [`packages/number-flow/src/lite.ts:186` — `computedAnimated`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L186)
