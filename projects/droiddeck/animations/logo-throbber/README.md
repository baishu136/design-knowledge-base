# 品牌形变旋转加载器（4617）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4617) · 独立 Web 演示录制，动图经过采样和停帧。

[![品牌形变旋转加载器（4617）](../../../../previews/droiddeck/4617.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4617)

ID：`droiddeck.animation.logo-throbber` · source-verified · 原项目未运行

Logo左侧形变、双侧绕中心旋转，中央球缩到.8后恢复。

适用：短时品牌加载反馈

不适用：大量列表实例、唯一无障碍进度反馈或复用Logo为通用无品牌资产

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `f65e7a3d436b`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
