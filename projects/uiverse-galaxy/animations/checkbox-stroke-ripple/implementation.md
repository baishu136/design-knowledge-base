# 实现原理

双轨协同：SVG 路径借 dasharray 30px,31px 与 dashoffset 31px→0px 实现进场 0.4s 慢画、退场 0.2s 快擦；:checked + .checkbox__symbol:after 挂载单次 1.5s @keyframes ripple-33 零额外节点生成波纹。

## 生命周期与快速触发

描边由 Transition 驱动可即时反向；取消勾选移除动画名使波纹立即中止，再次勾选重新播。

## 框架无关行为

输入：隐藏原生 <input type="checkbox"> 的 :checked 状态切换。

状态从 `{"checked": false, "stroke_dashoffset_px": 31, "ripple_scale": 0, "ripple_opacity": 0}` 到 `{"checked": true, "stroke_dashoffset_px": 0, "ripple_scale": 20, "ripple_opacity": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

全仓少数自带 .visuallyhidden、aria-hidden="true" 与 :focus 光环的优良实现；迁移只需补充 prefers-reduced-motion 与 :focus-visible。

## 性能（静态分析，无 FPS 或内存实测）

波纹仅动画化 scale/opacity，但 scale(20) 扩大临时图层边界；SVG dashoffset 触发微小 1em 区域矢量重绘，单控件极轻，千行全选需节制。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Checkboxes/Shoh2008_perfect-mouse-3.html:18` — `.checkbox-wrapper-33 tokens`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L18)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:21` — `--t-base`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L21)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:22` — `--t-fast`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L22)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:24` — `--e-out`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L24)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:91` — `.icon-checkbox path`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L91)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:99` — `checked ripple trigger`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L99)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:106` — `checked stroke draw`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L106)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:125` — `@keyframes ripple-33`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L125)
