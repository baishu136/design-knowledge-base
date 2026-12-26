# 实现原理

CSS 承担稳态位移 38px 与墨芯 scale；点击后 WAAPI 并行叠加三轨：滑块 0.32 压扁/0.68 回弹、两段式 circle() clip-path 扩散/回缩及开启态 3 粒墨珠弧线飞溅。

## 生命周期与快速触发

每次切换立即 cancelMotions() 取消所有在途 WAAPI，aria-checked 同步落位无错乱。

## 框架无关行为

输入：点击或键盘激活 .ink[role="switch"]。

状态从 `{"aria_checked": false, "knob_translate_x_px": 0, "fill_clip_path": "circle(0 at 23px 50%)", "core_scale": 1}` 到 `{"aria_checked": true, "knob_translate_x_px": 38, "fill_clip_path": "circle(80px at 61px 50%)", "core_scale": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

role="switch" + aria-checked；减动或暂停态跳过 WAAPI 且 CSS 时长归零。

## 性能（静态分析，无 FPS 或内存实测）

滑块与墨珠走合成属性，clip-path: circle() 面积仅 84×46px 且由 isolation:isolate 与 overflow:hidden 限定重绘范围。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/index.html:145` — `ink-knob transition`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L145)
- [`gallery/originals/index.html:506` — `ink-switch JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L506)
