# 保留速度的焦点环追随（4613）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4613) · 独立 Web 演示录制，动图经过采样和停帧。

[![保留速度的焦点环追随（4613）](../../../../previews/droiddeck/4613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4613)

ID：`droiddeck.animation.focus-glide` · source-verified · 原项目未运行

四边分别追逐新控件，前缘先走、尾缘延后；远距离可收成圆点再展开。

适用：手柄/键盘主导的设置、游戏启动器和TV界面

不适用：无焦点模型的纯触摸页面或未经测量的跨窗口坐标共享

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `f65e7a3d436b`。

[交互 HTML 演示](../../components/focus-host/examples/demo.html) · [范围与验证](../../components/focus-host/examples/example.json)
