# 实现原理

springValue 直接按真实经过秒数 t 求解析解 exp(-15t)*(d*cos(13t)+(v+15d)/13*sin(13t))，帧率无关且 0.48s 精确收敛；拖动先锁底部 90° 缺口再走 rubberBand(±135°, 22°) 与 0.32 档位柔度。

## 生命周期与快速触发

再次按下立即 position.stop() 并从当前视觉角度续算偏移，不跳角；减动变更取消 WAAPI 直接定位。

## 框架无关行为

输入：圆周指针拖动（bindDrag）或键盘方向键/PageUp/PageDown/Home/End。

状态从 `{"value": 4, "turn_deg": -27, "dragging": false}` 到 `{"value": "0..10 integer", "turn_deg": "-135 + value * 27", "dragging": false}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：bindDrag(horizontal:true)，触摸 7px 方向仲裁与全链路失焦/取消恢复。

## 无障碍

role="slider" 完整键盘；减动关闭 0.32 偏拉与翻转动画直接落位。

## 性能（静态分析，无 FPS 或内存实测）

解析公式每帧仅写自定义属性 --turn 驱动 rotate，零布局重排。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/index.html:565` — `detent dial math`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L565)
- [`gallery/originals/index.html:597` — `detent compliance`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L597)
- [`gallery/originals/interaction.mjs:30` — `springValue cutoff`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L30)
- [`gallery/originals/interaction.mjs:31` — `springValue decay`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L31)
- [`gallery/originals/interaction.mjs:32` — `springValue freq`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L32)
- [`gallery/originals/interaction.mjs:3` — `rubberBand`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L3)
