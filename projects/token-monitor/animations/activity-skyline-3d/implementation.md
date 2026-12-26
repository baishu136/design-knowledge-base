# 实现原理

按相机俯仰与偏航构建正交/透视投影矩阵，对每根棱柱执行解析面剔除与画家算法深度排序，叠加 4 档水晶通透高光与惯性角速度阻尼。

## 生命周期与快速触发

拖拽即刻打断机位过渡并接管视角；双击或切机位平滑回归。

## 框架无关行为

输入：在画布内拖拽旋转视角、切换预设机位或悬停柱体查看当日模拟用量。

状态从 `{"preset": "iso"}` 到 `{"preset": "skyline / top / free orbit"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

提供三个机位按钮与减动瞬切模式，无需依赖纯鼠标拖拽。

## 性能（静态分析，无 FPS 或内存实测）

纯 2D 路径批量绘制，免除 WebGL 上下文上限问题。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/dashboard/activitySkyline3d.js:12` — `exposeActivitySkyline3d`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/activitySkyline3d.js#L12)
