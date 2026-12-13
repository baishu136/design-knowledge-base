# 实现原理

圆周 C=2π(size/2−1.5)。高光偏移 −C(0.6+0.56g)，强度 0.9 sin(πg)。数据层透明度 q 与装饰层 1−q 互补，进度弧偏移 C(1−fraction)。分析上，共用圆心可避免换层时边缘跳动。Web 可用 SVG dashoffset 并分离装饰和数据分组。

## 生命周期与快速触发

失活后直接采用最新比例。切换 active 时清理并重置高光，更新比例本身不重播高光。

## 框架无关行为

输入：active 进入，随后 ratio 在未定义和已知值之间变化

状态从 `{"fraction": 1, "quota_alpha": 0}` 到 `{"fraction": "ratio ?? 1", "quota_alpha": "ratio 是否已定义"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

原环 aria-hidden 且不接收触摸，未看到局部减动判断。建议在独立文本中提供剩余额度。

## 性能（静态分析，无 FPS 或内存实测）

两组 SVG 叠绘且会重绘描边。固定圆周，离屏停止效果，避免每帧重新解码装饰图。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/frontend/appShell/cloud/CloudAvatarRing.tsx:23` — `CloudAvatarRing`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/src/frontend/appShell/cloud/CloudAvatarRing.tsx#L23)
- [`src/frontend/appShell/cloud/CloudAvatarRing.tsx:57` — `glintProps`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/src/frontend/appShell/cloud/CloudAvatarRing.tsx#L57)
- [`packages/ui/src/motion.ts:66` — `duration.slow`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/packages/ui/src/motion.ts#L66)
- [`packages/ui/src/motion.ts:25` — `easing.inOut`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/packages/ui/src/motion.ts#L25)
