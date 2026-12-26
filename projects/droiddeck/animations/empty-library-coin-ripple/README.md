# 斜向封面墙波纹与 3D 弹跳硬币（4622）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#4622) · 独立 Web 演示录制，动图经过采样和停帧。

[![斜向封面墙波纹与 3D 弹跳硬币（4622）](../../../../previews/droiddeck/4622.gif)](https://baishu136.github.io/design-knowledge-base/previews/#4622)

ID：`droiddeck.animation.empty-library-coin-ripple` · source-verified · 原项目未运行

-13° 斜向无尽漂移封面墙上，一枚金属硬币飞入砸击屏幕产生 1250 ms 径向涟漪波纹；之后任意点击墙面均可再次激起水波与 3D 翻转硬币。

适用：游戏库/画廊空状态彩蛋、欢迎页背景与品牌展示。

不适用：强干扰正文阅读的后台长驻高饱和滚动墙。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `bbb058a675f9`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
