# 实现原理

f=Round(clamp(on,0,1.3)×物理边长×0.29)。f>0 时方心边长 2f−1 或圆心半径 f−1。分析认为保留固定框有助于辨识未选项，迁移时只缩放内部图元。

## 生命周期与快速触发

初始已选 Jump(1)。回滚换目标不重置速度，Radio 按组更新，Busy 防止竞争。

## 框架无关行为

输入：mark.turn 或错误恢复旧选项

状态从 `{"on": 0}` 到 `{"on": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 直接显示最终图形和选中语义。

## 性能（静态分析，无 FPS 或内存实测）

仅绘少量基本图元。低分辨率取整会压缩可见中间态，检查细线闪烁。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`widget/toggle.go:41` — `mark.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L41)
- [`widget/toggle.go:67` — `NewCheckBox`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L67)
- [`widget/toggle.go:155` — `Radio.choose`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L155)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
