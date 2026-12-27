# overview

SlidableGestureDetector 归一化拖动距离，SlidableController 管理方向与比例。ActionPane 决定松手目标，motion 决定后层排布。pubspec 声明 Flutter ≥3.47.0、Dart ^3.13.0 和 material_ui ^1.0.0。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`lib/src/controller.dart:3` — `SlidableController.defaults`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L3)
- [`lib/src/controller.dart:5` — `kDefaultExtentRatio`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L5)
- [`lib/src/controller.dart:368` — `animateTo`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L368)
- [`lib/src/controller.dart:283` — `animateBack`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L283)
- [`lib/src/controller.dart:239` — `dispatchEndGesture`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/controller.dart#L239)
- [`lib/src/action_pane.dart:35` — `ActionPane`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane.dart#L35)
- [`lib/src/action_pane.dart:130` — `updateThresholds`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane.dart#L130)
- [`lib/src/action_pane.dart:190` — `handleEndGestureChanged`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/action_pane.dart#L190)
- [`lib/src/slidable.dart:304` — `Slidable.build`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/slidable.dart#L304)
- [`lib/src/gesture_detector.dart:110` — `handleDragEnd`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/gesture_detector.dart#L110)
- [`lib/src/actions.dart:8` — `CustomSlidableAction.defaults`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/actions.dart#L8)
- [`lib/src/actions.dart:95` — `effectiveForegroundColor`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/actions.dart#L95)
- [`lib/src/actions.dart:26` — `borderRadius`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/actions.dart#L26)
- [`lib/src/actions.dart:156` — `SlidableAction.spacing`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/actions.dart#L156)
- [`lib/src/actions.dart:132` — `autoClose`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/actions.dart#L132)
- [`lib/src/slidable.dart:25` — `closeOnScroll`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/slidable.dart#L25)
- [`lib/src/actions.dart:233` — `label`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/actions.dart#L233)
- [`lib/src/actions.dart:107` — `padding`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/lib/src/actions.dart#L107)
- [`pubspec.yaml:20` — `environment`](https://github.com/letsar/flutter_slidable/blob/1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c/pubspec.yaml#L20)
