# 行内手绘标注（2301）

`rough-notation.component.inline-markup` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2301) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

多行阅读、教程和重点提示

## 结构

原始文本 + 相邻 SVG → 每行多条 path。组合调用持有多个标注对象。

## 参数

每目标默认 800ms，普通线宽 2px、底部留量 5px、默认两笔。

## 交互状态

未挂载、隐藏、显示。SVG 透传指针，未提供悬停、按下、禁用或焦点样式。重播需先 hide。

## 输入、输出与状态

annotate(element, config) 返回 show、hide、remove 等方法。annotationGroup 接收有序对象数组。

## 反馈与生命周期

按 DOM 行框拆分总时间，再按每个路径长度比例分配局部时间。

## 框架无关迁移

在稳定布局后测量，用单一坐标空间保存行框。把视觉标记和语义强调分开。

## 最小用法（说明性片段，未编译）

```
const a = annotate(el, { type: 'underline', multiline: true })，调用 a.show()，卸载时调用 a.remove()。
```

## 限制

高频编辑文本、无限增长列表和依靠颜色传达唯一信息的界面。

## 源码

- [`src/model.ts:3` — `DEFAULT_ANIMATION_DURATION`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/model.ts#L3)
- [`src/render.ts:8` — `getOptions`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L8)
- [`src/render.ts:58` — `renderAnnotation`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L58)
- [`src/render.ts:55` — `parsePadding`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L55)
- [`src/render.ts:68` — `underline`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L68)
- [`src/render.ts:185` — `highlight`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L185)
- [`src/render.ts:214` — `path measurement`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L214)
- [`src/render.ts:211` — `stroke`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L211)
- [`src/render.ts:223` — `durationOffset`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L223)
- [`src/keyframes.ts:1` — `ensureKeyframes`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/keyframes.ts#L1)
- [`src/rough-notation.ts:87` — `attach`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L87)
- [`src/rough-notation.ts:110` — `attachListeners`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L110)
- [`src/rough-notation.ts:169` — `show`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L169)
- [`src/rough-notation.ts:188` — `hide`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L188)
- [`src/rough-notation.ts:197` — `remove`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L197)
- [`src/rough-notation.ts:215` — `render`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L215)
- [`src/rough-notation.ts:227` — `rects`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L227)
- [`src/rough-notation.ts:258` — `annotationGroup`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L258)
