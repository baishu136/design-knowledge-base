# 实现原理

每颗粒子位置是距上次切换时间的纯解析函数（无逐帧积分漂移），隧道离场粒子继续绕环 8 圈减速刹车；原版采用 WebGL2 + 6 级 RGBA16F Bloom，本演示以 WebGL2 加法着色器粒子与速度拖尾重建（无 GPU 时自动回退 Canvas 2D）。

## 生命周期与快速触发

任意时刻切换阵型即时从当前解析快照出发，绝不瞬移或炸飞。

## 框架无关行为

输入：点击切换四幕阵型（球体/环轨/螺旋/隧道）或拖动视角旋转，实时触发 1.9 s 错峰飞行。

状态从 `{"formation": "sphere"}` 到 `{"formation": "ring / spiral / tunnel"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

减动模式下定格清晰静态星座，支持按钮直接切换章节。

## 性能（静态分析，无 FPS 或内存实测）

GPU 单次绘制调用，离屏与隐藏标签页自动停帧。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/dashboard/recap/engine.js:15` — `exposeRecapEngine`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/dashboard/recap/engine.js#L15)
