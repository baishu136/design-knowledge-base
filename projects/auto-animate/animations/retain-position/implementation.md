# 实现原理

测量两次边界，按旧减新反向平移。若右边或下边不变，对应轴归零。仅尺寸变化时附带 width 或 height。分析：固定边可避免反向偏移和尺寸变换重复补偿。

## 生命周期与快速触发

重新分派前取消现有动画。迁移时先读取当前视觉矩形，再批量写入终态。

## 框架无关行为

输入：已测量的子项在新布局中仍存在

状态从 `{"translate": "旧位置减新位置", "size": "旧尺寸"}` 到 `{"translate": 0, "size": "新尺寸"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

初始化检查 prefers-reduced-motion。默认配置尊重偏好，插件或显式覆盖需单独处理。

## 性能（静态分析，无 FPS 或内存实测）

几何读取与尺寸插值可能造成重排。分开读写，纯换序只做 transform。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/index.ts:651` — `remain`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L651)
- [`src/index.ts:569` — `options`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L569)
- [`src/index.ts:529` — `getTransitionSizes`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L529)
- [`src/index.ts:461` — `animate`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L461)
- [`src/index.ts:1162` — `autoAnimate`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L1162)
