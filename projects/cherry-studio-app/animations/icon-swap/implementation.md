# 实现原理

图标槽常驻，子节点以 key 为生命周期边界。第一次呈现直接显示。分析上，欠阻尼让确认态有轻微越冲，而 clamp 保护透明度的合法域。迁移时用一个进度同时写两条绘制属性，避免按钮重新量宽。

## 生命周期与快速触发

useLayoutEffect 清理时取消旧动画。连续换 key 重新开始，新图标无需等待旧图标退出。

## 框架无关行为

输入：首次挂载之后 iconKey 改变

状态从 `{"scale": 0.85, "alpha": 0}` 到 `{"scale": 1, "alpha": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

useReducedMotion 与 ReduceMotion.System 两层检查。保留按钮本身的可访问名称。

## 性能（静态分析，无 FPS 或内存实测）

UI 线程共享值驱动变换，无逐帧改布局的需求。高频 key 抖动仍会反复挂载图标。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/frontend/features/chat/components/ChatWorkspace/components/ActionIconMorph.tsx:14` — `ActionIconMorph`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/src/frontend/features/chat/components/ChatWorkspace/components/ActionIconMorph.tsx#L14)
- [`src/frontend/features/chat/components/ChatWorkspace/components/ActionIconMorph.tsx:34` — `ActionIconGlyph`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/src/frontend/features/chat/components/ChatWorkspace/components/ActionIconMorph.tsx#L34)
- [`packages/ui/src/motion.ts:44` — `spring.morph`](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/packages/ui/src/motion.ts#L44)
