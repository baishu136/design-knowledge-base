# 实现原理

组方法同步启动全部子项，并未逐个等待完成事件。两项都按默认时长时，第二项偏移 800ms。注意 animationDuration=0 在组计算中贡献零，而单项 render 使用 || 回退到默认时长，可能出现重叠。禁用动画宜用 animate:false。

## 生命周期与快速触发

成员对象保存组偏移，重新分组会重写。组 hide 清除各自路径。宿主负责 remove 与解绑。

## 框架无关行为

输入：annotationGroup([...]).show()

状态从 `{"delay_ms": 0}` 到 `{"duration": "各项时长之和，正常非零配置"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

原配置支持 animate:false，未见跟随系统减少动态的判断。示例在该偏好下直接显示最终路径。

## 性能（静态分析，无 FPS 或内存实测）

组启动时就会生成全部路径，延后显示不等于延后分配。超长文档按可见段落分组。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/rough-notation.ts:258` — `annotationGroup`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L258)
- [`src/model.ts:3` — `DEFAULT_ANIMATION_DURATION`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/model.ts#L3)
- [`src/rough-notation.ts:215` — `render`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L215)
- [`src/render.ts:223` — `durationOffset`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/render.ts#L223)
- [`src/rough-notation.ts:169` — `show`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L169)
- [`src/rough-notation.ts:188` — `hide`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L188)
- [`src/rough-notation.ts:197` — `remove`](https://github.com/rough-stuff/rough-notation/blob/668ba82ac89c903d6f59c9351b9b85855da9882c/src/rough-notation.ts#L197)
