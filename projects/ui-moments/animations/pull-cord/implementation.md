# 实现原理

SVG 路径实时连接灯座与可拖拽坠饰，超过触发距离即刻翻转明暗状态并切换辉光，松手携速度交还二阶阻尼弹簧复位。

## 生命周期与快速触发

回弹途中再次抓住立即接管位置与速度。

## 框架无关行为

输入：向下拖拽越过阈值、快速轻拉或按空格切换。

状态从 `{"pull_px": 0, "lit": false}` 到 `{"pull_px": 0, "lit": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

支持按钮回车/空格直切与 aria-pressed 状态播报。

## 性能（静态分析，无 FPS 或内存实测）

单条 SVG 直线与轻量径向光源，零布局抖动。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/originals/color.html:191` — `#pull-cord`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/color.html#L191)
