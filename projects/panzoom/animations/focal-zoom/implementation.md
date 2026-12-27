# 实现原理

普通 HTML 且无额外边界时，q 表示相对于变换中心的指针向量。目标倍率 t = clamp(s × exp(±step/3))。要求 q/s − p 前后相等，即得新平移。scale 写在 translate 前。分析：消除连续追踪同一点时的漂移。

## 生命周期与快速触发

每次按当前状态继续计算，滚轮明确禁用过渡。触达上下限时优先约束倍率。启用 contain 后边界可能限制焦点保持。

## 框架无关行为

输入：指针位于视口内并触发绑定的滚轮事件

状态从 `{"scale": "s", "pan": "p"}` 到 `{"scale": "t", "pan": "p + q × (1/t − 1/s)"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：deltaY 为零时可以 deltaX 补充。原库还支持多指，示例只实现滚轮和单指平移。

## 无障碍

所查路径未发现系统减少动态判断。按钮和 reset 可传 animate:false。示例提供按钮替代、倍率读数和减少动态分支。

## 性能（静态分析，无 FPS 或内存实测）

焦点计算读取几何。宿主若在同一轮反复改布局可能强制同步测量。大图放大需评估纹理与清晰度。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/panzoom.ts:407` — `zoomWithWheel`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L407)
- [`src/panzoom.ts:347` — `zoomToPoint`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L347)
- [`src/panzoom.ts:305` — `zoom`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L305)
- [`src/panzoom.ts:95` — `origin`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L95)
- [`src/panzoom.ts:30` — `defaultOptions`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L30)
- [`src/css.ts:97` — `setTransform`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/css.ts#L97)
- [`src/panzoom.ts:149` — `setTransformWithEvent`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L149)
- [`src/panzoom.ts:257` — `constrainScale`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L257)
