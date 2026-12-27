# 实现原理

默认趋势为总差的符号。本位差与趋势相反时按方向加减一圈，圈长为 max+1。连续插件先找最高变化位，低位同值则覆盖为圈长乘趋势。分析：位权一致时可避免逆向跳字。移植时用整数行高表达增量，按列裁切。

## 生命周期与快速触发

原实现用 accumulate 叠加自定义变量，动画结束移除 is-spinning。示例重建轨道，不保留快速改值时的亚像素进度。

## 框架无关行为

输入：更新数值且动画可用

状态从 `{"delta": "−本位有向差"}` 到 `{"delta": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

默认 respectMotionPreference 开启。动画能力、可见性、文档状态任一不满足时走静态路径。

## 性能（静态分析，无 FPS 或内存实测）

每位含多个候选字形，成本随位数和显示数量增加。合并同帧更新，避免在滚动帧重新格式化。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`packages/number-flow/src/lite.ts:634` — `Digit`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L634)
- [`packages/number-flow/src/lite.ts:731` — `Digit.getDelta`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L731)
- [`packages/number-flow/src/plugins/continuous.ts:31` — `getDelta`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/plugins/continuous.ts#L31)
- [`packages/number-flow/src/lite.ts:70` — `NumberFlowLite.defaultProps`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L70)
- [`packages/number-flow/src/lite.ts:186` — `computedAnimated`](https://github.com/barvian/number-flow/blob/41c1be83b2180b28a4e56c42a8fea37f4cdaad63/packages/number-flow/src/lite.ts#L186)
