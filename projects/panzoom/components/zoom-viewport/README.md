# 焦点缩放视窗（5201）

`panzoom.component.zoom-viewport` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5201) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

图纸、地图、图片细节查看

## 结构

裁切视口 → 单个变换层，倍率和工具栏留在视口外

## 参数

HTML 中心原点，初始 1，默认 0.125 至 4。

## 交互状态

空闲、按下、单指拖动、双指缩放、按钮过渡。选中和禁用样式由宿主定义。悬停与焦点反馈需另配。

## 输入、输出与状态

Panzoom(element, options)。pan、zoom、zoomToPoint、zoomWithWheel、reset、destroy。监听 panzoomchange 等事件。

## 反馈与生命周期

内部用内容坐标保存平移，滚轮时校正锚点。按钮操作在 transform 之间过渡。

## 框架无关迁移

先统一局部坐标和原点，再引入边界与多指输入。保留滚动替代路径。

## 最小用法（说明性片段，未编译）

```
const view = Panzoom(layer)；在视口绑定 wheel → view.zoomWithWheel，退出时解绑并调用 view.destroy()。
```

## 限制

长文整页接管滚轮、屏幕阅读器唯一信息入口。

## 源码

- [`src/panzoom.ts:30` — `defaultOptions`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L30)
- [`src/panzoom.ts:60` — `Panzoom`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L60)
- [`src/panzoom.ts:288` — `pan`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L288)
- [`src/panzoom.ts:305` — `zoom`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L305)
- [`src/panzoom.ts:95` — `origin`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L95)
- [`src/css.ts:97` — `setTransform`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/css.ts#L97)
- [`src/css.ts:75` — `setTransition`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/css.ts#L75)
- [`src/panzoom.ts:347` — `zoomToPoint`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L347)
- [`src/panzoom.ts:407` — `zoomWithWheel`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L407)
- [`src/panzoom.ts:334` — `zoomInOut`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L334)
- [`src/panzoom.ts:422` — `reset`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L422)
- [`src/panzoom.ts:149` — `setTransformWithEvent`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L149)
- [`src/panzoom.ts:461` — `handleMove`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L461)
- [`src/panzoom.ts:535` — `destroy`](https://github.com/timmywil/panzoom/blob/1c8de6bc5d644419f22319243cb013aa2dda9ef7/src/panzoom.ts#L535)
