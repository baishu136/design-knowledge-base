# 可取消的阅读定位滚动（3616）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#3616) · 独立 Web 演示录制，动图经过采样和停帧。

[![可取消的阅读定位滚动（3616）](../../../../previews/cherry-studio/3616.gif)](https://baishu136.github.io/design-knowledge-base/previews/#3616)

ID：`cherry-studio.animation.smooth-scroll` · source-verified · 原项目未运行

显式导航平滑追近每帧重新采样的目标偏移，最后吸附准确位置。

适用：明确跳至某条消息

不适用：流式每token自动追随；原注释明确live-edge采用instant

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `c3263227592a`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
