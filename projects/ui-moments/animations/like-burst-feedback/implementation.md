# 实现原理

状态与数字先同步提交；新旧数字叠在同一 grid-area:1/1，以相同 380ms 时长与微过冲曲线分别 ±100%→0 与 0→∓100%，恒隔一整行高永不重叠；8 粒火花按奇偶半径 34/42px 与粒径 6/4px 错落放射。

## 生命周期与快速触发

快速连点立即 replaceChildren 更新数字槽，确保读数与真实计数一致，静态火花节点复播不泄漏 DOM。

## 框架无关行为

输入：点击或键盘激活 .like[aria-pressed]。

状态从 `{"aria_pressed": false, "count": 128, "heart_scale": 1, "ring_opacity": 0}` 到 `{"aria_pressed": true, "count": 129, "heart_scale": 1, "ring_opacity": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

aria-pressed + 计数 aria-live="polite"；减动直接切换实心与数字。

## 性能（静态分析，无 FPS 或内存实测）

四条 WAAPI 全作用于 scale/transform/opacity，8 个火花节点静态复用，零布局重排。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/actions.html:135` — `like-burst CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/actions.html#L135)
- [`gallery/originals/actions.html:347` — `like-burst JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/actions.html#L347)
- [`gallery/originals/actions.html:362` — `count roll timing`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/actions.html#L362)
- [`gallery/originals/actions.html:387` — `ring + sparks WAAPI`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/actions.html#L387)
