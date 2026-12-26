# 点赞爆发四轨联动与无重叠滚数（8617）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8617) · 独立 Web 演示录制，动图经过采样和停帧。

[![点赞爆发四轨联动与无重叠滚数（8617）](../../../../previews/ui-moments/8617.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8617)

ID：`ui-moments.animation.like-burst-feedback` · source-verified · 原项目未运行

点赞同步触发 520ms 心形 5 段弹跳、520ms 冲击波环、延迟 60ms 的 8 粒奇偶半径火花与 380ms 新旧计数同速无重叠滚动；取消仅克制 240ms 轻缩不放礼花。

适用：点赞、收藏、投票加一等正向情绪反馈。

不适用：严肃金融确认或无正向情绪意义的普通开关。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
