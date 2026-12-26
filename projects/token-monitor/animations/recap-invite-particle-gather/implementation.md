# 实现原理

离屏 4 倍超采样字符轮廓并识别四邻域边缘点赋予更亮高光，每颗微粒沿个体延迟曲线飞入目标晶格并保留微弱呼吸闪烁。

## 生命周期与快速触发

中途切换词组直接以当前位置作起点重聚，平滑无跳闪。

## 框架无关行为

输入：点击切换词组或重播聚拢，鼠标划过画布可轻轻扰动附近粒子。

状态从 `{"phase": "dispersed"}` 到 `{"phase": "glyph lattice"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

隐藏装饰画布并提供等义文字读数，减动模式下直接呈现完整稳定点阵。

## 性能（静态分析，无 FPS 或内存实测）

粒子数量随视口自限，隐藏页面暂停 rAF。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/recapInvite.js:14` — `GATHER_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/recapInvite.js#L14)
