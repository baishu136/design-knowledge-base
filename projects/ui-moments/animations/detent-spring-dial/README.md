# 刻度旋钮解析阻尼弹簧与吸合（8612）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8612) · 独立 Web 演示录制，动图经过采样和停帧。

[![刻度旋钮解析阻尼弹簧与吸合（8612）](../../../../previews/ui-moments/8612.gif)](https://baishu136.github.io/design-knowledge-base/previews/#8612)

ID：`ui-moments.animation.detent-spring-dial` · source-verified · 原项目未运行

圆周拖动时以 0.32 柔度围绕档位微拉，超界进双曲橡皮筋；松手或键盘步进由解析阻尼弹簧归位，跨档触发数字翻动与刻度弹跳。

适用：离散档位旋钮及帧率无关阻尼回弹控件。

不适用：无限多圈旋转编码器。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `a82d4693aa96`。

[交互 HTML 演示](../../components/detent-dial/examples/demo.html) · [范围与验证](../../components/detent-dial/examples/example.json)
