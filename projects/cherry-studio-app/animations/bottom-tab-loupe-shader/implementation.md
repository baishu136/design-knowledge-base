# 实现原理

上游使用 Skia SkSL RuntimeShader 对底部图标纹理做实时采样畸变，本库用 WebGL2 GLSL ES 3.00 独立重建胶囊透镜折射与 RGB 色散（无 GPU 自动回退 Canvas 2D）。

## 生命周期与快速触发

拖拽随时接管透镜位置并阻尼吸附至最近导航槽。

## 框架无关行为

输入：拖动滑镜或点击任意导航项，观察镜面惯性追踪与 WebGL2 折射/色散边缘。

状态从 `{"tab": 0}` 到 `{"tab": "selected"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

保留原生 tablist/tab 键盘聚焦与 aria-selected，减动模式下透镜无延迟直达。

## 性能（静态分析，无 FPS 或内存实测）

单张全宽低高画布片元着色，成本可控；隐藏页停帧。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`packages/ui/src/components/bottom-tab-bar/bottom-tab-bar-lens-frame/bottom-tab-bar-loupe-shader.ts:3` — `LOUPE_CANVAS_BLEED_X`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/packages/ui/src/components/bottom-tab-bar/bottom-tab-bar-lens-frame/bottom-tab-bar-loupe-shader.ts#L3)
