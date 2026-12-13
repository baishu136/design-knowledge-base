# 实现原理

设菜单宽为 M，沿月付到年付的完整轨道 left(t) = M × (0.02 + 0.48 × B(t / 500ms))。B 为贝塞尔按时间求值的进度。首尾外边距均为 2% M。分析：曲线前段斜率较大，接近终点时变缓，短时间内给出明确方向。上游未声明曲线选择动机。

若改用绘制层平移，起点保留 2% M，再移动 48% M。只在滑块恰为 48% M 时，这段行程等于自身宽度。该换算是迁移推导，上游实际修改 left。选中文字轨道与底块同时开始。

## 生命周期与快速触发

保留同一节点，切回时重新定向。收起只改变可见性，位置和 version 仍可保留。快速重开遇到旧标签时，版本可能在主项仍为 Free 时被意外改变。

## 框架无关行为

输入：version 改为 annual 或 monthly。次底块位置选择器独立于 mode，文字强调还要求 Premium。

状态从 `{"mode": "premium", "version": "monthly", "left_pct": 2, "monthly": "#000", "annual": "#b8b8b8"}` 到 `{"mode": "premium", "version": "annual", "left_pct": 50, "monthly": "#b8b8b8", "annual": "#000"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：激活标签或在无障碍版使用键盘改变单选项。没有拖拽跟随、释放速度或惯性。

## 无障碍

参考页使用 hidden，无键盘路径或减少动态规则。无障碍版保留原生单选语义，focus-visible 映射到可见区域。reduce 时 production.css 取消所有相关 transition，保留选中终态。 Tab 先进入当前已选周期。只更新视觉焦点，不能让装饰滑块成为第三个 tab stop。

## 性能（静态分析，无 FPS 或内存实测）

绝对定位元素的 left 插值可能触发布局与重绘，影响范围需要在目标浏览器分析。避免在每帧读取几何并同步写样式。迁移到 transform 后单独测试缩放中端点与裁切；未实测 GPU 或帧率。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`skills/smooth-option-switcher/references/styles.css:77` — `.version-menu {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L77)
- [`skills/smooth-option-switcher/references/styles.css:114` — `.menu-slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L114)
- [`skills/smooth-option-switcher/references/styles.css:93` — `.monthly, .annual {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L93)
- [`skills/smooth-option-switcher/references/styles.css:169` — `#premium:checked ~ #monthly:checked`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L169)
- [`skills/smooth-option-switcher/references/styles.css:175` — `#premium:checked ~ #annual:checked`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L175)
- [`skills/smooth-option-switcher/references/styles.css:181` — `#annual:checked ~ .btn-wrapper .menu-slider`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L181)
- [`skills/smooth-option-switcher/references/styles.css:144` — `#premium:checked ~ .btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L144)
- [`skills/smooth-option-switcher/references/README.md:18` — `## Directly observed evidence`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L18)
- [`skills/smooth-option-switcher/references/README.md:36` — `## Reconstructed, not extracted`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L36)
- [`skills/smooth-option-switcher/references/production.css:44` — `@media (prefers-reduced-motion: reduce)`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L44)
- [`skills/smooth-option-switcher/references/production.css:31` — `color: #666`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L31)
