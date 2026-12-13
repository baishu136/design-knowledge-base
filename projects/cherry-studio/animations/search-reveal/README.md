# 搜索框展开与延后交还入口（3618）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3618) · 独立 Web 演示录制，动图经过采样和停帧。

[![搜索框展开与延后交还入口（3618）](../../../../previews/cherry-studio/3618.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3618)

ID：`cherry-studio.animation.search-reveal` · source-verified · 原项目未运行

按钮隐去，容器横向伸展，输入区同时增宽和显现。收回到按钮大小后图标才淡入。

适用：设置页、有限宽度的列表工具栏。

不适用：一直依赖多条件搜索的工作区。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `1fa4611dbb5a`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
