# 实现原理

每列预置 11 格（0..9,0），滚前读 DOMMatrixReadOnly(transform).m42 捕获实时 Y 像素，上升滚至索引 10 结束后静默折回 0，下降由 10 滚向目标，差值 <0.5px 直接落位。

## 生命周期与快速触发

连发打断无缝续接实时 m42；松手/失焦立即清双定时器；触边清连发并重播轻晃。

## 框架无关行为

输入：点击/长按加减按钮或 spinbutton 键盘步进。

状态从 `{"value": 8, "leading_zero_opacity": 0.28}` 到 `{"value": "0..99", "settled_wrap_zero": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：加减按钮经 bindDrag 托管长按连发与全链路取消恢复。

## 无障碍

role="spinbutton" 完整键盘步进；减动直接切换 transform。

## 性能（静态分析，无 FPS 或内存实测）

纯 transform translateY/translate 合成驱动，极限 22Hz 连发仅读两列 m42。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/index.html:786` — `odometer roll WAAPI`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L786)
- [`gallery/originals/index.html:829` — `odometer accelerate`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L829)
- [`gallery/originals/index.html:747` — `odometer-stepper JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L747)
