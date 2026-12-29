# 双向回笔下划线（2801）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#2801) · 独立 Web 演示录制，动图经过采样和停帧。

[![双向回笔下划线（2801）](../../../../previews/rough-notation/2801.gif)](https://baishu136.github.io/design-knowledge-base/previews/#2801)

ID：`rough-notation.animation.return-stroke` · source-verified · 原项目未运行

沿文字底边画出一笔，第二笔从另一端折返，形成轻微的不重合。

适用：短标题、单个关键词

不适用：行距过窄或容易与链接混淆的文本

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。独立 HTML 覆盖本条关键轨道，参数差异见示例说明。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `668ba82ac89c`。

[交互 HTML 演示](../../components/inline-markup/examples/demo.html) · [范围与验证](../../components/inline-markup/examples/example.json)
