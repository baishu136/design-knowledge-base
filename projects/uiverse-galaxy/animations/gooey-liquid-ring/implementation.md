# 实现原理

半径 64 的圆周长约为 402.12 px，偏移至 -403 px 实现无缝闭环；feGaussianBlur(7) 后经 feColorMatrix alpha×20 - 10 二值化重塑边缘，并叠加偏移模糊阴影层。

## 生命周期与快速触发

CSS 播放控制与滤镜解耦，暂停时瞬时保留当前液态桥接形态。

## 框架无关行为

输入：挂载即循环；支持暂停与调整液态粘滞阈值观察融球连接程度。

状态从 `{"stroke_dashoffset_px": 0}` 到 `{"stroke_dashoffset_px": -403}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

独立示例补充 aria-label 与减动静止帧。

## 性能（静态分析，无 FPS 或内存实测）

SVG feGaussianBlur 会触发离屏光栅化；建议限定单实例小画幅使用。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`loaders/fanishah_wicked-wasp-20.html:4` — `filter#gegga`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/loaders/fanishah_wicked-wasp-20.html#L4)
