# 实现原理

仅通过三角函数与距离场驱动 25 个像素格亮度，零图片资源且极易适配深浅主题。

## 生命周期与快速触发

随时切换模式立即平滑按当前时钟相位求值。

## 框架无关行为

输入：切换波形模式或暂停播放，对比单套网格下的不同相位场函数。

状态从 `{"phase": 0}` 到 `{"phase": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

补充 role="status" 与暂停按钮，减动模式下展示静止代表帧。

## 性能（静态分析，无 FPS 或内存实测）

单层 Canvas 25 个圆点，CPU 占用极低。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`packages/ui/src/components/loading/dot-matrix-square-19.tsx:8` — `CYCLE_DURATION_MS`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/packages/ui/src/components/loading/dot-matrix-square-19.tsx#L8)
- [`packages/ui/src/components/loading/dot-matrix-square-20.tsx:8` — `CYCLE_DURATION_MS`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/packages/ui/src/components/loading/dot-matrix-square-20.tsx#L8)
- [`packages/ui/src/components/loading/prism-sweep.tsx:4` — `CYCLE_DURATION_MS`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/packages/ui/src/components/loading/prism-sweep.tsx#L4)
