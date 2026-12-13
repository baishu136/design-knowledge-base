# 实现原理

普通流滑块的宽度取外轨内容区一半。分析公式为 x(t) = 半轨宽 × B(t / 500ms)，B 为按时间求值的 CSS 贝塞尔缓动。颜色在 100ms 内完成，标题及子菜单同时受同一 checked 驱动。分析：曲线前段斜率较大，接近终点时变缓，短时间内给出明确方向。上游未声明曲线选择动机。

迁移到 Compose 或 RN 时用测得的内容宽度扣除内边距后再折半，保留一个指示器，在绘制层平移。滑块参考系和上层文字参考系有细微差别。

## 生命周期与快速触发

不卸载滑块，CSS 从当前视觉状态改向，无 JS 结束队列。快速反向可能缩短实际行程。不要根据滑块位置推断下一次点击会命中谁。

## 框架无关行为

输入：mode 切换，version 单独切换不触发主位移。

状态从 `{"mode": "free", "translate_x_self_pct": 0, "free_color": "#EFEFEF"}` 到 `{"mode": "premium", "translate_x_self_pct": 100, "free_color": "#acacac", "accessible_free_color": "#666"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：激活标签或在无障碍版使用键盘改变单选项。没有拖拽跟随、释放速度或惯性。

## 无障碍

参考页使用 hidden，无键盘路径或减少动态规则。无障碍版保留原生单选语义，focus-visible 映射到可见区域。reduce 时 production.css 取消所有相关 transition，保留选中终态。

## 性能（静态分析，无 FPS 或内存实测）

固定尺寸的 transform 通常无需逐帧排版，文字变色可能重绘。同一时段子菜单仍在改布局，不能据此断言整个控件仅走合成线程。测量时分别隔离这两组属性。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`skills/smooth-option-switcher/references/example.html:14` — `mode + version`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/example.html#L14)
- [`skills/smooth-option-switcher/references/styles.css:19` — `.btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L19)
- [`skills/smooth-option-switcher/references/styles.css:33` — `.main-content {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L33)
- [`skills/smooth-option-switcher/references/styles.css:131` — `.slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L131)
- [`skills/smooth-option-switcher/references/styles.css:45` — `.free-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L45)
- [`skills/smooth-option-switcher/references/styles.css:144` — `#premium:checked ~ .btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L144)
- [`skills/smooth-option-switcher/references/styles.css:165` — `translateX(100%)`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L165)
- [`skills/smooth-option-switcher/references/README.md:18` — `## Directly observed evidence`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L18)
- [`skills/smooth-option-switcher/references/README.md:36` — `## Reconstructed, not extracted`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/README.md#L36)
- [`skills/smooth-option-switcher/references/production.css:44` — `@media (prefers-reduced-motion: reduce)`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L44)
- [`skills/smooth-option-switcher/references/production.css:31` — `color: #666`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L31)
