# 实现原理

同一组配额行共享 groupDurationMs 保证齐步抵达 100%；完成辉光提前 252 ms 触发避免停顿感；扣除值由幽灵副条延迟滞后收拢。

## 生命周期与快速触发

重置动画途中再次发生更新立即捕获当前进度无缝衔接。

## 框架无关行为

输入：点击模拟消耗看幽灵衰减，或点击周期重置观察同步回满与 700 ms 完成光晕。

状态从 `{"remaining_pct": 34}` 到 `{"remaining_pct": 100}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

文本读数与进度条同步更新，减动模式下直接跳至目标值且禁用辉光。

## 性能（静态分析，无 FPS 或内存实测）

纯 transform: scaleX 与 opacity，零宽度重排。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/limits/resetMotion.js:8` — `FULL_PERCENT`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/limits/resetMotion.js#L8)
- [`src/electron/renderer/limits/resetAnimator.js:12` — `GLOW_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/limits/resetAnimator.js#L12)
