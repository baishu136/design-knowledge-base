# 实现原理

待机三箭头按 160ms 错峰播放 1.6s 呼吸波；过 extent-12px 映射为 snap+sqrt((x-snap)/12)*12 形成末端磁吸，外包 20px 橡皮筋；仅 pointerup(released=true) 且达位置或速度预判才提交。

## 生命周期与快速触发

pointercancel/blur/visibilitychange 传 released=false 绝不误提交，平滑弹回 0；完成态阻塞重拖。

## 框架无关行为

输入：水平拖拽滑块或键盘聚焦激活（event.detail === 0）。

状态从 `{"x_px": 0, "progress": 0, "done": false}` 到 `{"x_px": 168, "progress": 1, "done": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：bindDrag(horizontal:true)，触摸 7px 横纵仲裁与 100ms 速度窗口。

## 无障碍

原生 <button> 滑块支持键盘 Space/Enter 直接确认，aria-live 播报 Confirmed，减动停掉箭头波浪。

## 性能（静态分析，无 FPS 或内存实测）

填充层 scaleX 与滑块 translateX/scale 全属合成属性，零重排。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/gestures.html:119` — `swipe-confirm CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L119)
- [`gallery/originals/gestures.html:411` — `swipe magnetic snap`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L411)
- [`gallery/originals/gestures.html:417` — `swipe velocity commit`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L417)
- [`gallery/originals/gestures.html:387` — `swipe completion pop`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L387)
- [`gallery/originals/interaction.mjs:31` — `springValue decay`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L31)
