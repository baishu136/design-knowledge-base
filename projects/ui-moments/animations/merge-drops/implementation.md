# 实现原理

feGaussianBlur(stdDeviation="7") 与 feColorMatrix alpha 斜率 22、偏移 -9 将两枚圆形合成光滑代谢融球，外层叠加二维橡皮筋阻尼与磁吸。

## 生命周期与快速触发

拖拽随时接管位置；松手根据距离阈值决定吸附合并或弹回待机位。

## 框架无关行为

输入：拖动小液滴或点击演示融合/分离。

状态从 `{"merged": false}` 到 `{"merged": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

提供键盘/按钮切换合并分离态与状态提示。

## 性能（静态分析，无 FPS 或内存实测）

小画幅 SVG 滤镜渲染轻盈，避免放大至整屏。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/visual.html:234` — `#merge-drops`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/visual.html#L234)
