# 候选栏橡皮筋、高摩擦惯性与面板向下揭幕（9817）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9817) · 独立 Web 演示录制，动图经过采样和停帧。

[![候选栏橡皮筋、高摩擦惯性与面板向下揭幕（9817）](../../../../previews/cyime/9817.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9817)

ID：`cyime.animation.candidate-rubberband-and-panel-curtain` · source-verified · 原项目未运行

候选条越界以 0.5x 阻尼跟手偏移并 150ms 回弹，甩动采 4x 高摩擦速停；覆盖面板在固定槽内做 240ms 强调减速向下揭幕与 180ms 收起，且收起同步裁切触摸区绝不挡盲打。

适用：输入法候选栏/覆盖面板与固定高度槽位内的瞬时工具抽屉。

不适用：需要推动下方流式内容重新排版的页面折叠面板。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `d989f28c0360`。

[交互 HTML 演示](../../components/adaptive-candidate-bar/examples/demo.html) · [范围与验证](../../components/adaptive-candidate-bar/examples/example.json)
