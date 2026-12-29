# 实现原理

每段按 CSS ease-in-out 过渡。前后各一次全幅、半幅摆动后归零。减少动态分支用等时长外圈从橙色到透明。分析：保留反馈同时不改变当前步骤。

## 生命周期与快速触发

检查 wrapper 挂载与显示状态。移除类、读 offsetWidth 后重新加类。只接受提醒动画结束事件，并用时长加 150ms 的计时器兜底。示例用 Web Animations 取消后重启。

## 框架无关行为

输入：动作步骤尚未完成且没有等待，或对可见提示主动 nudge

状态从 `{"x_px": 0}` 到 `{"x_px": 0, "cleanup": "移除提醒类"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

位置不动的闪边仍有变化，另用文字说明未满足的操作条件。示例增加状态读数。

## 性能（静态分析，无 FPS 或内存实测）

原库为重启做一次同步布局读取，连续按键要防止重复抖动。阴影动画有重绘开销，范围限制在卡片。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`packages/driver/src/renderer/controls.ts:15` — `nudgeIfGated`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/renderer/controls.ts#L15)
- [`packages/driver/src/tour/nudge.ts:45` — `nudge`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/nudge.ts#L45)
- [`packages/driver/src/tour/nudge.ts:16` — `untilAnimationEnds`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/tour/nudge.ts#L16)
- [`packages/driver/src/styles/driver.css:81` — `driver-nudge-shake`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/driver.css#L81)
- [`packages/driver/src/styles/driver.css:104` — `driver-nudge-flash`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/driver.css#L104)
- [`packages/driver/src/styles/driver.css:124` — `reduced shake`](https://github.com/nilbuild/driver.js/blob/7c442ae7e2722585de297ffe97b6e3e99e951b45/packages/driver/src/styles/driver.css#L124)
