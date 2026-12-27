# 实现原理

AnimatedBuilder 通过 FractionallySizedBox 设置主轴因子 p。横向改变宽度，纵向改变高度。每项分得 pA × 自身权重/权重总和。分析：用户能较早看到操作数量，狭窄阶段可能看不清文字。

## 生命周期与快速触发

控制器在关闭时保护部分重开路径。示例支持进度重定向，半程暂停仅用于对照。未实现全滑删除。

## 框架无关行为

输入：非删除面板拖动或调用控制器打开、关闭

状态从 `{"ratio": 0, "visible": 0}` 到 `{"ratio": "±e", "visible": "eW"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：默认 e=0.5。无速度时，向开在整行 25% 处可打开，向关到相同位置则关闭。有速度时按方向分类。

## 无障碍

未在所查 motion 类中发现单独的减少动态策略。示例提供按钮替代与即时收尾，关闭或半开时禁用操作层输入。

## 性能（静态分析，无 FPS 或内存实测）

每帧变化约束可能引发子项布局。复用不变的 child，限制文本行数，测试大字号。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`lib/src/action_pane_motions.dart:29` — `StretchMotion`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane_motions.dart#L29)
- [`lib/src/controller.dart:3` — `SlidableController.defaults`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L3)
- [`lib/src/controller.dart:5` — `kDefaultExtentRatio`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L5)
- [`lib/src/controller.dart:368` — `animateTo`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L368)
- [`lib/src/controller.dart:283` — `animateBack`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L283)
- [`lib/src/controller.dart:239` — `dispatchEndGesture`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L239)
- [`lib/src/action_pane.dart:130` — `updateThresholds`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane.dart#L130)
- [`lib/src/action_pane.dart:190` — `handleEndGestureChanged`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane.dart#L190)
- [`lib/src/slidable.dart:304` — `Slidable.build`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/slidable.dart#L304)
- [`lib/src/gesture_detector.dart:110` — `handleDragEnd`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/gesture_detector.dart#L110)
