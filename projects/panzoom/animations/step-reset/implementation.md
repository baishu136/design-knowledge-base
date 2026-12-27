# 实现原理

按钮将当前倍率乘 exp(±0.3)，默认允许动画。reset 默认强制应用受约束起点。写入 transition 与新 transform 后由浏览器插值。分析：相同点击次数带来可逆的比例变化，触顶截断除外。

## 生命周期与快速触发

重复点击基于逻辑目标累乘。panzoomchange 表示变换提交，不能据此断言 CSS 过渡已经结束。

## 框架无关行为

输入：zoomIn、zoomOut 或 reset，保留调用默认动画选项

状态从 `{"scale": "当前倍率", "pan": "当前偏移"}` 到 `{"scale": "受限步进结果或 startScale", "pan": "复位返回受约束起点"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

所查路径未发现系统减少动态判断。按钮和 reset 可传 animate:false。示例提供按钮替代、倍率读数和减少动态分支。

## 性能（静态分析，无 FPS 或内存实测）

复位避免对宽高做逐帧动画。需要等待可见收尾时应同时考虑 transitioncancel、无变化与禁用动画。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/panzoom.ts:334` — `zoomInOut`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L334)
- [`src/panzoom.ts:422` — `reset`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L422)
- [`src/panzoom.ts:30` — `defaultOptions`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L30)
- [`src/panzoom.ts:149` — `setTransformWithEvent`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L149)
- [`src/css.ts:75` — `setTransition`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/css.ts#L75)
- [`src/css.ts:97` — `setTransform`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/css.ts#L97)
- [`src/panzoom.ts:305` — `zoom`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L305)
