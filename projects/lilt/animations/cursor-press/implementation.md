# 实现原理

in=3×press−2×lift/3，水平方向每边收 in，垂直每边收 in/2，整体再移 (shiftX,shiftY−lift)。Bump 按幅度×ω×e 加速度冲量。分析认为快速压下与低阻尼释放可区分接触和松开，迁移时单独保存 press、lift 与 shift。

## 生命周期与快速触发

换曲线并 Set 新目标，保留未耗尽的速度。方向键会清除指针来源，取消释放依然回弹。

## 框架无关行为

输入：OK、方向键、指针或模态切换

状态从 `{"press": 0, "lift": 0}` 到 `{"press": "按住 1，释放 0", "lift": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：每轴指针相对目标中心的差乘 0.12 后限制在 ±3，再与手动 Lean 相加。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 用稳定反色与按住标记代替摆动。

## 性能（静态分析，无 FPS 或内存实测）

偏移只改变绘制位置。低算力可去掉悬停偏移和跃迁，保持确认边界。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`ui/cursor.go:52` — `Cursor.pressed`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L52)
- [`ui/cursor.go:153` — `Cursor.draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L153)
- [`ui/cursor.go:88` — `Cursor.update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L88)
- [`ui/theme.go:54` — `CursorLead`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L54)
- [`ui/focus.go:274` — `navigate`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/focus.go#L274)
- [`ui/layers.go:196` — `layerStack.add`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L196)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
