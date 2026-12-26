# 实现原理

蓄力用 WAAPI scale(0→1) 与延迟 55% 启动的微颤并行，1100ms 定时提交；提前松手读 getComputedStyle(fill).scale 交给 springValue 弹回 0；完成后 data-done 触发胶囊缩圆、文案 blur 淡出与对勾 dashoffset 描边。

## 生命周期与快速触发

松手、pointercancel、blur、visibilitychange、keyup 均立即清定时器并从实时进度回弹；完成态阻塞重入。

## 框架无关行为

输入：指针或键盘 Space/Enter 持续按住。

状态从 `{"holding": false, "done": false, "width_px": 168, "fill_scale_x": 0, "check_dashoffset": 24}` 到 `{"holding": false, "done": true, "width_px": 50, "fill_scale_x": 1, "check_dashoffset": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：单点按住并拦截 contextmenu 防止长按菜单打断。

## 无障碍

键盘长按等价、aria-live 播报短按提示与完成；减动下仍须按满 1100ms 维持防误触。

## 性能（静态分析，无 FPS 或内存实测）

蓄力阶段纯 scale/translate；完成瞬间 width 与 blur(3px) 仅作用于单按钮一次。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/index.html:662` — `hold duration`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L662)
- [`gallery/originals/index.html:685` — `hold tremble`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L685)
- [`gallery/originals/index.html:223` — `hold morph transition`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L223)
- [`gallery/originals/index.html:229` — `hold check stroke`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L229)
