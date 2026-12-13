# 实现原理

raw=dragFrom+start−pointer，位置先限界。附加量 R=sign(over)×view×(1−1/(1+0.55×|over|/view))，view 非正时为零。内容偏移 −pos−R。条长 max(max(view²/(view+limit),4)−越界量,2)。分析建议保持限界与视觉阻力分离。

## 生命周期与快速触发

新按下重置起点与 step。已接管的移动不再发给原按键。原 Scroll 分支只列 Down、Move、Up，移植要补 pointercancel。

## 框架无关行为

输入：越过输入阈值且主轴可滚动

状态从 `{"pos": "dragFrom", "step": 0}` 到 `{"pos": "clamp(pos+8×step,0,limit)", "pull": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：|dx|+|dy|≥4 才尝试捕获。纵向含相等，横向需更大。末步为 last−current。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 保留跟手，释放立即限界。

## 性能（静态分析，无 FPS 或内存实测）

拖动按样本 Jump，step 没除以 dt。高刷新与合并事件会改变甩动距离。测采样间隔，速度归一化属于改编。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`widget/scroll.go:334` — `Scroll.HandlePointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L334)
- [`anim/spring.go:51` — `RubberBand`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L51)
- [`widget/scroll.go:401` — `thumb`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L401)
- [`widget/scroll.go:150` — `Scroll.wave`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L150)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
