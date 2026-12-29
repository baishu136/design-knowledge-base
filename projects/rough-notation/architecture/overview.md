# overview

RoughAnnotationImpl 管理挂载和测量，renderAnnotation 把几何操作转成路径，ensureKeyframes 注入描边动画。annotationGroup 给每个对象设置累计延迟。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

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
