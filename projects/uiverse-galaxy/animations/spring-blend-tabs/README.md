# linear() 弹簧反色滑动选项卡（7620）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7620) · 独立 Web 演示录制，动图经过采样和停帧。

[![linear() 弹簧反色滑动选项卡（7620）](../../../../previews/uiverse-galaxy/7620.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7620)

ID：`uiverse-galaxy.animation.spring-blend-tabs` · source-verified · 原项目未运行

点击切换时白色滑块沿全仓唯一 CSS linear() 弹簧过冲曲线滑移，并通过 mix-blend-mode: difference 实现零双份 DOM 反色文字穿透。

适用：Admin12121 原作；独立重写保留键盘 :focus-visible 焦点框与减动瞬时切换。

不适用：未经作用域隔离直接粘贴进宿主全局样式表或并发数十实例。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
