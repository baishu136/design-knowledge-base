# 实现原理

按每轴中心差的符号选择前缘，零差时两边都用 Lead。Ease 分支每步清零速度，误差按指数缩小。分析认为不同收敛率能产生方向性，省去延时队列。移植时保持屏幕空间常驻层，先换目标再画边界。

## 生命周期与快速触发

中途反向按前一目标中心重新分配快慢边。失焦收缩，再获焦从新中心 Jump。宽或高不足 1 不绘。

## 框架无关行为

输入：焦点目标或屏幕可见矩形变化

状态从 `{"edges": "原四边，首次取新框中心"}` 到 `{"edges": "目标可见矩形，失焦收至旧目标中心"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 立即显示目标轮廓并保留键盘焦点。

## 性能（静态分析，无 FPS 或内存实测）

每次沿祖先求裁剪，反色需面板支持。缓存静态祖先，避免在浏览器逐行交替读写布局。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`ui/cursor.go:88` — `Cursor.update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L88)
- [`ui/cursor.go:139` — `edgeSpring`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L139)
- [`ui/theme.go:54` — `CursorLead`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/theme.go#L54)
- [`ui/cursor.go:153` — `Cursor.draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/cursor.go#L153)
- [`ui/focus.go:172` — `finder.better`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/focus.go#L172)
- [`ui/focus.go:259` — `finder.weight`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/focus.go#L259)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
