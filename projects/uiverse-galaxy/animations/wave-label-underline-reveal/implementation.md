# 实现原理

通用兄弟组合器 ~ 将 input 伪类映射至 .bar 与 .label-char。内联 --index 乘 0.05s 零 JS 生成字符波浪；.bar:before(left:50%) 与 :after(right:50%) 同步将 width 从 0 扩至 50% 拼成中心展开底线。

## 生命周期与快速触发

快速失焦时各字符退场仍带原延迟，末尾字符滞后回落；生产若希望退场利落可将常态 delay 置 0s。

## 框架无关行为

输入：.input:focus（上浮+下划线）与 .input:valid（失焦保持标签高位）。

状态从 `{"label_translate_y_px": 0, "label_font_size_px": 18, "label_color": "#999", "bar_half_width_pct": 0}` 到 `{"label_translate_y_px": -20, "label_font_size_px": 14, "label_color": "#5264AE", "bar_half_width_pct": 50}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

源码清除 outline:none 且拆字干扰读屏；生产须保留焦点提示、拆分节点设 aria-hidden 并配完整 sr-only 标签，减动下归零延迟。

## 性能（静态分析，无 FPS 或内存实测）

原实现过渡 font-size 与 width 且写 transition:all 会触发重排；迁移推荐改为 transform scale + scaleX 零重排实现。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:5` — `.wave-group HTML --index`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L5)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:44` — `.wave-group .label-char`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L44)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:49` — `.wave-group floating label active`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L49)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:66` — `.wave-group .bar:before/.bar:after`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L66)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:80` — `.wave-group underline focus expand`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L80)
