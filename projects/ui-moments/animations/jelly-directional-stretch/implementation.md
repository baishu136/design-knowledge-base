# 实现原理

外层平移并缩放，内层以 rotate(θ) scale(1+s, 1-0.6s) rotate(-θ) 分解实现任意方向定向拉伸而不旋转方块朝向；拖动按容器缩放还原局部像素，松手以 0.35 倍速度注入二维 springValue。

## 生命周期与快速触发

回弹途中再次按下立即 position.stop() 续接当前坐标；拖拽中忽略键盘 nudge；失焦自动弹回中心。

## 框架无关行为

输入：二维指针拖拽或键盘方向键轻推冲击。

状态从 `{"x_px": 0, "y_px": 0, "stretch": 0, "drag_scale": 1}` 到 `{"x_px": 0, "y_px": 0, "stretch": 0, "drag_scale": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：二维自由拖拽（bindDrag horizontal:true），自动换算容器缩放。

## 无障碍

aria-keyshortcuts 支持方向键施加 14px / 300 速度冲击；减动关闭拉伸并用 150ms 归位定时器。

## 性能（静态分析，无 FPS 或内存实测）

声明 will-change: transform，仅更新 transform 与 CSS 变量，零布局重排。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/visual.html:134` — `jelly-pad CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/visual.html#L134)
- [`gallery/originals/visual.html:354` — `jelly stretch formula`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/visual.html#L354)
- [`gallery/originals/visual.html:371` — `jelly rubberBand 18`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/visual.html#L371)
- [`gallery/originals/visual.html:376` — `jelly velocity spring`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/visual.html#L376)
- [`gallery/originals/interaction.mjs:31` — `springValue decay`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L31)
