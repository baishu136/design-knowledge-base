# 实现原理

CursorShape 将目标左边界右移 cut 并从宽度扣除同量。实际框还由四边跟随。业务触发读 progress，不能等可见框消失。分析建议将阈值计时与绘制进度分开，跨平台由事件控制一次性闩锁。

## 生命周期与快速触发

提前松开会 Set(0)，快速再按可从尚未回零的 Current 继续。达到阈值之后松手不能撤销已提交动作。hold=0 改走普通释放。

## 框架无关行为

输入：设置正的 hold 并在 idle、非忙时按下 OK

状态从 `{"progress": "当前值，初次 0"}` 到 `{"progress": 1, "fired": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：拖动接管发送取消释放，已触发任务不自动取消。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 保留可读倒计时和等价的二次确认。

## 性能（静态分析，无 FPS 或内存实测）

每步要求重画光标，通常无需重排。后台暂停后避免补算不可见时间。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`widget/button.go:130` — `Button.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L130)
- [`widget/button.go:48` — `NewButton`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L48)
- [`widget/button.go:163` — `Button.CursorShape`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L163)
- [`widget/options.go:60` — `HoldToConfirm`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/options.go#L60)
- [`widget/button.go:105` — `Button.done`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L105)
- [`ui/cursor.go:88` — `Cursor.update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L88)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
