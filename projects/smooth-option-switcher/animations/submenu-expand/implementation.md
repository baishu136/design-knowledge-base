# 实现原理

菜单定位点由右半区的 (50%,66%) 回到左上，负半幅平移消失，缩放回到单位矩阵。标题另用 300ms 轨道。圆点的宽度与两侧 gap 同步缩小，释放空间给两个标签。分析：曲线前段斜率较大，接近终点时变缓，短时间内给出明确方向。上游未声明曲线选择动机。

层叠交接也在插值。收起时标题的 z-index 从 1 向 200 变化，菜单固定为 150。终态看似正确仍可能在途中收到错误输入。迁移时可在固定容器内保持两层，选择状态立即决定谁可点击，另用变换通道处理绘制。不要让标题退场回调负责提交计费状态。

## 生命周期与快速触发

无显式防抖或取消任务。Chromium 暂停收起到 25ms 时，在右半中心左偏 25px 点击，参考版从 Free + 年付变为 Free + 月付。实测时刻和位置不可扩展成通用阈值。独立示例按 checked 直接切换 pointer-events。

## 框架无关行为

输入：mode 从 Free 到 Premium，反向切换收起。周期选择不重建子树。

状态从 `{"menu_top_pct": 66, "menu_left_pct": 50, "menu_translate_pct": [-50, -50], "menu_scale": 0.6, "gap_px": 8, "dot_width_px": 4, "title_z": 200, "inner_opacity": 0}` 到 `{"menu_top_pct": 0, "menu_left_pct": 0, "menu_translate_pct": [0, 0], "menu_scale": 1, "gap_px": 0, "dot_width_px": 0, "dot_opacity": 0, "title_z": 1, "title_y_px": 10, "title_scale": 0.7, "title_opacity": 0, "inner_opacity": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：激活标签或在无障碍版使用键盘改变单选项。没有拖拽跟随、释放速度或惯性。

## 无障碍

参考页使用 hidden，无键盘路径或减少动态规则。无障碍版保留原生单选语义，focus-visible 映射到可见区域。reduce 时 production.css 取消所有相关 transition，保留选中终态。 收起时次组输入 display:none，标签仍留在绘制树内。Premium 焦点环放在常驻父容器。

## 性能（静态分析，无 FPS 或内存实测）

top、left、gap 与点宽可能让主线程重新布局，文字、透明度与 z-index 也可能重绘或重排图层。优先限制作用区域。低性能设备可固定两列布局，只动画缩放和透明度，但这会改变间距轨迹。无逐帧 JS 或需要清理的定时器。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`skills/smooth-option-switcher/references/styles.css:64` — `.premium {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L64)
- [`skills/smooth-option-switcher/references/styles.css:77` — `.version-menu {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L77)
- [`skills/smooth-option-switcher/references/styles.css:107` — `.dot {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L107)
- [`skills/smooth-option-switcher/references/styles.css:114` — `.menu-slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L114)
- [`skills/smooth-option-switcher/references/styles.css:144` — `#premium:checked ~ .btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L144)
- [`skills/smooth-option-switcher/references/styles.css:151` — `translateY(10px)`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L151)
- [`skills/smooth-option-switcher/references/styles.css:158` — `gap: 0;`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L158)
- [`skills/smooth-option-switcher/references/styles.css:160` — `.dot { width: 0`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L160)
- [`skills/smooth-option-switcher/references/README.md:18` — `## Directly observed evidence`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L18)
- [`skills/smooth-option-switcher/references/README.md:36` — `## Reconstructed, not extracted`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L36)
- [`skills/smooth-option-switcher/references/production.css:26` — `#free:checked ~ #monthly`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L26)
- [`skills/smooth-option-switcher/references/production.css:35` — `#free:focus-visible`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L35)
- [`skills/smooth-option-switcher/references/production.css:44` — `@media (prefers-reduced-motion: reduce)`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L44)
- [`skills/smooth-option-switcher/scripts/verify.cjs:103` — `rapid round trips`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/scripts/verify.cjs#L103)
- [`skills/smooth-option-switcher/references/production.css:31` — `color: #666`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L31)
