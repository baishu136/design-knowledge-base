# 侧滑操作行（8201）

`flutter-slidable.component.action-row` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8201) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

列表行次级动作

## 结构

Slidable → Stack → ActionPane 与前景内容 → SlidableAction

## 参数

默认面板为半行，动作 flex 为 1，图文间距 4，默认动画 200ms。

## 交互状态

关闭、拖动、松手吸附、展开、执行后关闭。可禁用手势。悬停、按压与焦点外观由按钮主题决定，无独立持久选中状态。

## 输入、输出与状态

startActionPane、endActionPane、enabled、direction、closeOnScroll、controller。SlidableAction.onPressed 接收上下文。

## 反馈与生命周期

手势主轴位移除以行长得到有符号比例。根据方向选择面板，按阈值和速度决定开合。示例只展示右侧非删除模式。

## 框架无关迁移

把开合决策、可见区域和后层动画分开。用相同进度切换四种实现，保证关闭后操作不可聚焦。

## 最小用法（说明性片段，未编译）

```
Slidable(endActionPane: ActionPane(motion: const DrawerMotion(), children: [SlidableAction(label: "收藏", onPressed: (_) {})]), child: row)
```

## 限制

只有滑动入口的关键操作、与同轴拖拽排序强冲突的条目。

## 源码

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
