# 实现原理

开启 multiline 后，行 i 获得 D×wᵢ/Σw。行内路径 j 再获得该行时间的 Lⱼ/ΣL。每笔独立 ease-out。高亮使用行框中心和 0.95 倍框高。分析：按宽度分摊可避免短尾行停留过久。

## 生命周期与快速触发

显示中重复 show 走无动画重绘。hide 清空旧路径。尺寸改变后须重测。示例让显式按钮从头重播。

## 框架无关行为

输入：首次 show 或 hide 后重新 show

状态从 `{"dash_offset": "L"}` 到 `{"dash_offset": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

原配置支持 animate:false，未见跟随系统减少动态的判断。示例在该偏好下直接显示最终路径。

## 性能（静态分析，无 FPS 或内存实测）

测量文本和 getTotalLength 需要浏览器几何信息。批量读取，避免逐帧重新建线。大量 SVG 描边动画可能增加绘制成本。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/render.ts:185` — `highlight`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L185)
- [`src/model.ts:3` — `DEFAULT_ANIMATION_DURATION`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/model.ts#L3)
- [`src/render.ts:58` — `renderAnnotation`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L58)
- [`src/render.ts:55` — `parsePadding`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L55)
- [`src/render.ts:8` — `getOptions`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L8)
- [`src/rough-notation.ts:227` — `rects`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L227)
- [`src/rough-notation.ts:215` — `render`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L215)
- [`src/render.ts:214` — `path measurement`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L214)
- [`src/render.ts:223` — `durationOffset`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L223)
- [`src/keyframes.ts:1` — `ensureKeyframes`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/keyframes.ts#L1)
- [`src/rough-notation.ts:169` — `show`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L169)
- [`src/rough-notation.ts:110` — `attachListeners`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L110)
