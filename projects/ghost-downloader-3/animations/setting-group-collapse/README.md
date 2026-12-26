# 设置卡片组高度展开与收起（9314）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9314) · 独立 Web 演示录制，动图经过采样和停帧。

[![设置卡片组高度展开与收起（9314）](../../../../previews/ghost-downloader-3/9314.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9314)

ID：`ghost-downloader-3.animation.setting-group-collapse` · source-verified · 原项目未运行

点击设置组或嵌套设置卡时容器高度 200ms OutCubic 平滑伸展或折叠至 0，展开后解除高度锁死；右侧箭头旋转委托 QFW ExpandButton。

适用：桌面设置手风琴分组与二次展开配置卡。

不适用：高频动态列表或含上百个重型子项的容器。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `17b7576163af`。

[交互 HTML 演示](../../components/collapsible-setting-group-nav/examples/demo.html) · [范围与验证](../../components/collapsible-setting-group-nav/examples/example.json)
