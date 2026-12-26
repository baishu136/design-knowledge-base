# 实现原理

线性 Animatable 驱动 15 点实测 Hermite 样条缩放（235ms 后停止写图层），drawWithCache 缓存径向光晕与 Screen 混合 4 枚方片，最后 drawContent() 保持文字永在顶层锐利。

## 生命周期与快速触发

连打同键立即取消旧动画并 snapTo(0f) 重播；手写笔书写态自动跳过；删除键告警时隐藏炫光让位。

## 框架无关行为

输入：PointerEventPass.Initial 旁观任意 DOWN，或滑动追亮 slideLit 切 true。

状态从 `{"scale": 1.0, "elapsed_ms": 0, "hold_alpha": 0.4}` 到 `{"scale": 1.0, "min_scale": 0.667, "peak_scale": 1.052, "hold_alpha_after_release": 0.0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：全旁观不消费触摸，兼容三星式跨键滑动追亮。

## 无障碍

基于 Compose Animatable，自动遵循系统动画时长缩放。

## 性能（静态分析，无 FPS 或内存实测）

不重组键帽、不改命中区；双开关关闭时零协程与 pointerInput 挂载。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt:258` — `keyGlowScale`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt#L258)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt:32` — `KEY_GLOW_DURATION_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt#L32)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt:33` — `KEY_CAP_DURATION_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt#L33)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt:35` — `KEY_GLOW_HOLD_ALPHA`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt#L35)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt:36` — `KEY_GLOW_RELEASE_MS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt#L36)
