# 实现原理

控制点随指针横纵移动并在松手后按二阶欠阻尼谐振方程衰减归零，真实呈现拉得越偏、余震越久的物理反馈。

## 生命周期与快速触发

余震中再次按下立即钳制控制点，绝不产生突变跳变。

## 框架无关行为

输入：拖拽弦身任一点释放或按空格/按钮拨弦。

状态从 `{"deflection_px": 0}` 到 `{"deflection_px": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

支持焦点后空格键拨弦，减动模式下静态展示基准弦。

## 性能（静态分析，无 FPS 或内存实测）

仅更新单条 path d 属性，开销可忽略。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/gestures.html:274` — `#elastic-string`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L274)
