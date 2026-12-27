# 实现原理

重建离场位置后锁定宽高、绝对定位并禁用命中。删除与邻项布局并行。表格行额外冻结单元格。分析：固定旧位置可防止父项塌缩时文字被拖走。

## 生命周期与快速触发

finish 或禁用时清理临时样式和占位。独立演示使用 inert 副本并在取消与结束时回收。

## 框架无关行为

输入：删除已知子项

状态从 `{"scale": 1, "opacity": 1}` 到 `{"scale": 0.98, "opacity": 0, "attached": false}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

初始化检查 prefers-reduced-motion。默认配置尊重偏好，插件或显式覆盖需单独处理。

## 性能（静态分析，无 FPS 或内存实测）

脱流层短时增加绘制成本。避免复制带 ID、活动媒体或昂贵状态的子树。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/index.ts:909` — `remove`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L909)
- [`src/index.ts:569` — `options`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L569)
- [`src/index.ts:770` — `cleanUp`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L770)
- [`src/index.ts:815` — `preserveRowLayout`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L815)
- [`src/index.ts:1162` — `autoAnimate`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L1162)
