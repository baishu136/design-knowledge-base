# overview

**按键。** 先从根到焦点预览，再从焦点向上冒泡。领取 Press 的节点继续收到 Repeat 和 Release。未被领取的方向键和 Back 交给导航。Fires 接受每次 Repeat 或未重复且未取消的 Release。NewKeyPoller 默认去抖阈值 2，首重复等待 0.2 s，间隔从 0.07 s 逐次乘 0.9，最低 0.03 s。导航比较静止位置、方向与投影带，再按 13×主轴距离²+侧向距离²等条件择优。

**指针。** 悬停命中可聚焦祖先会改变焦点，按下派发 OK Press。位移 |dx|+|dy| 达到 4 后才尝试交给拖动处理器。成功接管会给原控件一次 Canceled Release。长按达到阈值已触发的任务不能靠松手撤销。

**并发。** Control.run 忙时拒绝重复提交。回调在 goroutine 内执行，完成后 ui.Do 进入帧间临界区。布尔/单选等控件先写新值，回调报错回滚。Input 忙时继续改缓冲，成功再追报最新值，失败会回到旧值。分析建议另设版本号保护长编辑，切页时明确取消在途工作。Busy 与禁用样式是两个概念。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`ui/input.go:160` — `inputManager.dispatch`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L160)
- [`ui/input.go:252` — `inputManager.pointer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/input.go#L252)
- [`ui/focus.go:172` — `finder.better`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/focus.go#L172)
- [`ui/focus.go:259` — `finder.weight`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/focus.go#L259)
- [`ui/focus.go:274` — `navigate`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/focus.go#L274)
- [`ui/keypoll.go:24` — `NewKeyPoller`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/keypoll.go#L24)
- [`widget/control.go:81` — `Control.run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/control.go#L81)
- [`ui/app.go:77` — `Do`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L77)
- [`widget/input.go:70` — `Input.report`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/input.go#L70)
- [`widget/toggle.go:67` — `NewCheckBox`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L67)
- [`widget/toggle.go:155` — `Radio.choose`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/toggle.go#L155)
- [`widget/chip.go:107` — `chipRow`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L107)
- [`widget/chip.go:132` — `report`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/chip.go#L132)
- [`ui/layers.go:291` — `layerStack.back`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L291)
