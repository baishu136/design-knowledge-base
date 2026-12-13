# 实现原理

只有 over>2 才启动。前进取 min(24t,over)，因此净行程时间取决于字宽。align>0.5 时绘制偏移为 over−scroll。分析认为停顿便于读首尾，移植时让返回轨道单独判断静止。

## 生命周期与快速触发

换文本或模式 restart，失焦或不溢出时按阶段复位。返回中不累计下一轮起点停留。

## 框架无关行为

输入：文字实际溢出且 Always 或祖先聚焦

状态从 `{"phase": "holdStart", "scroll": 0}` 到 `{"phase": "holdStart", "scroll": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 提供可手动横滚的全文或多行详情。

## 性能（静态分析，无 FPS 或内存实测）

字宽测量缓存，滚动时逐帧裁剪绘字。限制同时运行的 Always 文本数量。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`widget/label.go:52` — `NewLabel`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/label.go#L52)
- [`widget/label.go:140` — `Label.Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/label.go#L140)
- [`ui/geom.go:122` — `ScaleFor`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/geom.go#L122)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
