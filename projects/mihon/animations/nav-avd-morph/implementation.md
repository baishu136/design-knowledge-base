# 实现原理

将复杂 path morph 替换为双段旋转、帧对齐路径位移与旋转过冲双轨解耦，兼顾零卡顿与鲜明节奏感。

## 生命周期与快速触发

重复触发反向收拢或从首帧重启，不堆积冗余节点。

## 框架无关行为

输入：点击任一图标或一键重播全部三轨矢量动画。

状态从 `{"active": false}` 到 `{"active": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

图标作为装饰配清晰按钮语义标签，减动模式下直达目标姿态。

## 性能（静态分析，无 FPS 或内存实测）

纯矢量变换，清晰度随 DPR 无损缩放。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/src/main/res/drawable/animated_caret_flip.xml:55` — `duration`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/app/src/main/res/drawable/animated_caret_flip.xml#L55)
- [`app/src/main/res/drawable/animated_more_enter.xml:42` — `duration`](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/app/src/main/res/drawable/animated_more_enter.xml#L42)
