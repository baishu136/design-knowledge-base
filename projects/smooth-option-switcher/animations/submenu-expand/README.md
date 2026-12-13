# 计费子菜单原位展开与标题退场（5613）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5613) · 独立 Web 演示录制，动图经过采样和停帧。

[![计费子菜单原位展开与标题退场（5613）](../../../../previews/smooth-option-switcher/5613.gif)](https://baishu136.github.io/design-knowledge-base/previews/#5613)

ID：`smooth-option-switcher.animation.submenu-expand` · source-verified · 无头 Chromium 156 的两份静态参考页，覆盖选中、插值、键盘与减弱动态。快速往返出现误命中，详见运行记录。

Premium 标题向下缩小并淡出，紧凑预览扩成可选的月付与年付，分隔点消失，浅色次滑块出现。

适用：一项带有强依赖的二级选择，展开后仍能容纳两个短标签。

不适用：长文案、任意层级菜单，或必须在任一帧严格命中但未隔离点击权限的页面。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。

[运行证据](../../references/browser-checks.md) · [独立示例](../primary-glide/examples/README.md)

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `190a9fca0dca`。

[交互 HTML 演示](../primary-glide/examples/switcher.html) · [范围与验证](../primary-glide/examples/example.json)
