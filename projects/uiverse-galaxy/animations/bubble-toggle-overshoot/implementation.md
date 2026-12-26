# 实现原理

利用 :checked + .slider 同步驱动四轨：底色、滑块 left 与双图标 scale 共享 200ms 过冲曲线（y2=1.51），拖尾伪元素走 200ms ease-in-out，在终点附近形成“圆球微弹超前、拖尾追上”的气泡质感。

## 生命周期与快速触发

原生 :checked 瞬切，CSS Transition 实时反转未完成轨道，高频连点不失步。

## 框架无关行为

输入：<input type="checkbox"> 的 :checked 状态切换。

状态从 `{"checked": false, "bg": "rgb(131, 131, 131)", "circle_left_px": 3, "cross_scale": 1, "checkmark_scale": 0}` 到 `{"checked": true, "bg": "rgb(0, 218, 80)", "circle_left_px": 25, "cross_scale": 0, "checkmark_scale": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

原片段用 display:none 隐藏 checkbox 会导致键盘不可达，且无 prefers-reduced-motion；迁移必须改为视觉隐藏 + role="switch" + 焦点环 + 减动归零。

## 性能（静态分析，无 FPS 或内存实测）

图标 scale 属合成层，但滑块与拖尾条用 left 与 transition:all 会逐帧触发布局重排；迁移建议改为 transform: translateX(22px)。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Toggle-switches/Galahhad_modern-quail-75.html:22` — `.switch custom properties`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L22)
- [`Toggle-switches/Galahhad_modern-quail-75.html:27` — `--switch-transition`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L27)
- [`Toggle-switches/Galahhad_modern-quail-75.html:125` — `.slider::before`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L125)
- [`Toggle-switches/Galahhad_modern-quail-75.html:140` — `.switch input:checked+.slider .checkmark`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L140)
- [`Toggle-switches/Galahhad_modern-quail-75.html:156` — `.switch input:checked+.slider .circle`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L156)
