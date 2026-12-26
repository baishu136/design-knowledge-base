# 实现原理

指示页签与各柱条独立绑定 3D 旋转与高度缩放轨道，保持文字始终可读同时突出切换空间层次。

## 生命周期与快速触发

快速连续切换直接重定向到目标槽位与新数据集。

## 框架无关行为

输入：点击或按左右方向键切换 Tab。

状态从 `{"rotateY_deg": 0, "translateZ_px": 0}` 到 `{"rotateY_deg": 180, "translateZ_px": 14}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

完整 role="tablist"/role="tab" 与方向键导航，减动下瞬时切换高度与高亮。

## 性能（静态分析，无 FPS 或内存实测）

纯合成层 transform，重排成本为零。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/index.html:445` — `#leaf-tabs`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L445)
