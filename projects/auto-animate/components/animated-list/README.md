# 自动让位列表容器（3201）

`auto-animate.component.animated-list` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3201) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

过滤、排序、插入和删除

## 结构

定位父项及稳定身份的直接子项

## 参数

默认基础时间 250ms，入场 1.5 倍，退出层级 100。尺寸由宿主测量。

## 交互状态

已有、进入、离场、禁用。悬停、按下、焦点和选中由宿主实现。退出项不接收指针。

## 输入、输出与状态

autoAnimate(parent, options) 返回控制器，可 enable、disable 和 destroy。输出为 DOM 排布与动画。

## 反馈与生命周期

比较旧坐标和新布局，保留节点补位，离场节点临时脱流。

## 框架无关迁移

将数据变更、测量与播放分离。键盘删除前把焦点移回稳定控件。

## 最小用法（说明性片段，未编译）

```
const controller = autoAnimate(list)；卸载时调用 controller.destroy()。
```

## 限制

节点循环复用的虚拟长列表、位置由另一套 transform 引擎拥有的元素。

## 源码

- [`src/index.ts:1162` — `autoAnimate`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L1162)
- [`src/index.ts:569` — `options`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L569)
- [`src/index.ts:651` — `remain`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L651)
- [`src/index.ts:722` — `add`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L722)
- [`src/index.ts:909` — `remove`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L909)
- [`src/index.ts:529` — `getTransitionSizes`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L529)
- [`src/index.ts:461` — `animate`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L461)
- [`src/index.ts:770` — `cleanUp`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L770)
- [`src/index.ts:815` — `preserveRowLayout`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L815)
