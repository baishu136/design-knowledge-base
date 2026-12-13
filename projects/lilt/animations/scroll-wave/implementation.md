# 实现原理

k=min(|index−focus|,7)，无焦点取 0。响应秒数为 0.29×(1+stagger×k)，阻尼比 0.75。无子项时让内容自身 Shift。分析认为反向补偿能消除父级跳位，移植应以静止矩形计算 Reveal。

## 生命周期与快速触发

再次滚动叠加 Shift，保持当前速度。全局 waveSprings 每轮重填，多个不同 stagger 的滚动区共享同组地址，需测试相互影响。

## 框架无关行为

输入：Reveal 或键盘滚动改变目标偏移

状态从 `{"parent": "previous", "child_shift": 0}` 到 `{"parent": "to", "child_shift": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 直接落位并显露聚焦行。

## 性能（静态分析，无 FPS 或内存实测）

一次波形遍历直接子项并查焦点，不等于虚拟列表。低端长列表可只保留单一内容偏移。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`widget/scroll.go:150` — `Scroll.wave`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L150)
- [`widget/scroll.go:215` — `Scroll.Reveal`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L215)
- [`widget/scroll.go:251` — `Scroll.ArrowScroll`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L251)
- [`widget/scroll.go:59` — `NewScroll`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L59)
- [`widget/chip.go:107` — `chipRow`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L107)
- [`widget/scroll.go:401` — `thumb`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L401)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
