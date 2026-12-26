# 非对称 SVG 路径描边与波纹扩散（7615）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7615) · 独立 Web 演示录制，动图经过采样和停帧。

[![非对称 SVG 路径描边与波纹扩散（7615）](../../../../previews/uiverse-galaxy/7615.gif)](https://baishu136.github.io/design-knowledge-base/previews/#7615)

ID：`uiverse-galaxy.animation.checkbox-stroke-ripple` · source-verified · 原项目未运行

勾选时 SVG 勾号 400ms 平滑绘出且中心爆出 1.5s 扩散至 20 倍的淡出波纹；取消时勾号 200ms 快速擦除。

适用：表单勾选、待办打勾、条款同意。

不适用：千行数据表同帧全选批量播放 scale(20) 波纹。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `adbd2adde0a2`。

[交互 HTML 演示](../../components/svg-ripple-checkbox/examples/demo.html) · [范围与验证](../../components/svg-ripple-checkbox/examples/example.json)
