# 实现原理

FlexEntranceTransition 按 flex 预排最终尺寸。右侧面板每项 x=(1−p)A+p bᵢ，左侧则从负自身宽度开始。方向决定绘制顺序，命中测试反序。分析：同一时钟产生不同位移速度，无须人为添加错峰延迟。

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

附着期监听进度，更新父数据偏移并标记绘制，detach 移除监听。避免在每帧重做完整布局，重叠按钮需核对命中顺序。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`lib/src/action_pane_motions.dart:89` — `DrawerMotion`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane_motions.dart#L89)
- [`lib/src/controller.dart:3` — `SlidableController.defaults`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L3)
- [`lib/src/controller.dart:5` — `kDefaultExtentRatio`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L5)
- [`lib/src/controller.dart:368` — `animateTo`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L368)
- [`lib/src/controller.dart:283` — `animateBack`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L283)
- [`lib/src/controller.dart:239` — `dispatchEndGesture`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L239)
- [`lib/src/action_pane.dart:130` — `updateThresholds`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane.dart#L130)
- [`lib/src/action_pane.dart:190` — `handleEndGestureChanged`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane.dart#L190)
- [`lib/src/slidable.dart:304` — `Slidable.build`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/slidable.dart#L304)
- [`lib/src/gesture_detector.dart:110` — `handleDragEnd`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/gesture_detector.dart#L110)
- [`lib/src/flex_entrance_transition.dart:170` — `performLayout`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/flex_entrance_transition.dart#L170)
- [`lib/src/flex_entrance_transition.dart:116` — `markNeedsOffsets`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/flex_entrance_transition.dart#L116)
- [`lib/src/flex_entrance_transition.dart:236` — `paint`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/flex_entrance_transition.dart#L236)
- [`lib/src/flex_entrance_transition.dart:111` — `detach`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/flex_entrance_transition.dart#L111)
