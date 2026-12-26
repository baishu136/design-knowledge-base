# 实现原理

每帧采用闭式欠阻尼解析公式步进 8 组状态量，避免掉帧发散；长距离飞行自动抬高弧线曲率并按切线旋转指针朝向。

## 生命周期与快速触发

飞行中途点击新目标直接携带现有速度无缝转向。

## 框架无关行为

输入：点击画板内任意目标点或按钮自动巡航，观察速度拉伸、转角惯性与抵达脉动。

状态从 `{"x": 80, "y": 120}` 到 `{"x": "target", "y": "target"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

提供按钮触发巡航站点，减动模式下直接定位并显示抵达环。

## 性能（静态分析，无 FPS 或内存实测）

纯 Canvas/DOM 轻量变换，无布局抖动。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/renderer/components/BrowserCursorAnimation.ts:8` — `Spring`](https://github.com/CherryHQ/cherry-studio/blob/1fa4611dbb5ad63a71de45b3086f9963d8ec29a0/src/renderer/components/BrowserCursorAnimation.ts#L8)
