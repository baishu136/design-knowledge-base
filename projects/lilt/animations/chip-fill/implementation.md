# 实现原理

w=min(fill×labelW,1.25×labelW,chipW)，x=(chipW−w)/2，y=H−3，物理宽度正值才画。分析认为以字宽为基准便于适配不等宽项，迁移时限制最大值以免越界。

## 生命周期与快速触发

同状态不重复启动。Choice 构造时直接 Jump，运行中两项分别朝 0 和 1 运动。Toggles 失败按旧位集恢复。

## 框架无关行为

输入：SetOn 改变选中状态

状态从 `{"fill": 0}` 到 `{"fill": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 直接切换短横线。

## 性能（静态分析，无 FPS 或内存实测）

不改变文本布局。横排另有 Scroll 波形，保留常驻节点可避免反复分配。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`widget/chip.go:39` — `NewChip`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L39)
- [`widget/chip.go:90` — `Chip.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L90)
- [`widget/chip.go:155` — `NewChoice`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L155)
- [`widget/chip.go:201` — `NewToggles`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L201)
- [`widget/chip.go:132` — `report`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L132)
- [`widget/chip.go:107` — `chipRow`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L107)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
