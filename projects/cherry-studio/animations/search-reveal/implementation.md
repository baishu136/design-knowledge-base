# 实现原理

外框和输入区各自插值宽度，内层百分比相对正在变化的父宽。状态切换即转焦点，无需等图标淡入。分析上，延迟可避免两个搜索图标重叠。迁移时固定收起锚点，显式区分占位宽度与透明度。

## 生命周期与快速触发

非空 Esc 仅清空，再次 Esc 才收起并回焦。清除按钮一次清空并收起。空值失焦自动收起，不强夺焦点。受控模式由父级回传新值。

## 框架无关行为

输入：激活触发器、清除、空值失焦或 Esc

状态从 `{"width_px": 32, "input_width": "0", "input_alpha": 0, "trigger_alpha": 1}` 到 `{"width": "100% 或设置变体 min(13.75rem,28cqw)", "input_width": "100%", "input_alpha": 1, "trigger_alpha": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

aria-hidden 按可见性切换。animated=false 时延迟与时长都归零。

## 性能（静态分析，无 FPS 或内存实测）

两层 width 会引发布局，工具栏中检查兄弟节点挤压。避免把搜索请求绑定到宽度帧。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/renderer/components/CollapsibleSearchBar.tsx:26` — `CollapsibleSearchBar`](https://github.com/CherryHQ/cherry-studio/blob/1fa4611dbb5ad63a71de45b3086f9963d8ec29a0/src/renderer/components/CollapsibleSearchBar.tsx#L26)
- [`src/renderer/components/CollapsibleSearchBar.tsx:56` — `handleClear`](https://github.com/CherryHQ/cherry-studio/blob/1fa4611dbb5ad63a71de45b3086f9963d8ec29a0/src/renderer/components/CollapsibleSearchBar.tsx#L56)
