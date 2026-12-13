# 实现原理

三点 i=−1,0,1，向上 2×|sin(7t−0.8i)|。t 从 Busy 开始。结果 y=cy+(1−result)H。错误另对 X Kick(−260)。ListItem 只换尾件，Input 叠加等待点。分析认为等待门槛可减少闪烁，保留独立状态和单一时钟即可移植。

## 生命周期与快速触发

Busy 时 run 拒绝重入。回调经 ui.Do 完成，错误即使很快也会显示。after 可提早关弹窗。调度器不会替业务取消 goroutine。

## 框架无关行为

输入：存在回调且通过 Busy 守卫

状态从 `{"state": "idle", "label_y": 0}` 到 `{"state": "idle", "label_y": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 静态忙碌文案与结果播报，去掉抖动。

## 性能（静态分析，无 FPS 或内存实测）

只在慢等待时重复重绘三点，检查慢总线下的清屏成本。不要在帧锁内等待 IO。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`widget/control.go:184` — `drawDots`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L184)
- [`widget/control.go:171` — `shake`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L171)
- [`widget/button.go:48` — `NewButton`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L48)
- [`widget/button.go:130` — `Button.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L130)
- [`widget/button.go:105` — `Button.done`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L105)
- [`widget/list.go:100` — `ListItem.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/list.go#L100)
- [`widget/input.go:70` — `Input.report`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/input.go#L70)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
