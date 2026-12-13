# 实现原理

Bump(3) 施加速度而非把目标抬高 3。自然角频率 ω=2π/0.63。当前 lift 为 h 时，中心上移 h，左右各扩大 2h/3，上下各扩大 h/3。欠阻尼会产生负 h，直接产生落地压缩。迁移时将屏幕坐标焦点框与层内滚动分开计算。

## 生命周期与快速触发

后续 Kick 叠加到现有速度，根页关闭被拒不会触发起跳。失焦收至中心，clear 会重置所有位移。

## 框架无关行为

输入：已有顶层时压入非 Toast 层，或成功关闭顶层

状态从 `{"lift": 0, "press": 0}` 到 `{"lift": 0, "focus": "新层或恢复的焦点"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

可反色时绘制反色圆角，否则退回描边。未确认全局减动开关，移植建议禁用脉冲但保持焦点可见。

## 性能（静态分析，无 FPS 或内存实测）

单标量叠加到四边后像素对齐，无需给每行加弹簧。检查小尺寸下收缩到不足一个像素的消失条件。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`ui/cursor.go:69` — `Cursor.Leap`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L69)
- [`ui/cursor.go:153` — `Cursor.draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L153)
- [`ui/layers.go:226` — `layerStack.close`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L226)
- [`ui/layers.go:216` — `cursor.Leap`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L216)
- [`anim/value.go:77` — `Value.Bump`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L77)
- [`ui/theme.go:60` — `CursorLeap`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L60)
