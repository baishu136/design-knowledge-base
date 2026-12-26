# 底部标签栏液态玻璃放大镜 Shader（1619）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1619) · 独立 Web 演示录制，动图经过采样和停帧。

[![底部标签栏液态玻璃放大镜 Shader（1619）](../../../../previews/cherry-studio-app/1619.gif)](https://baishu136.github.io/design-knowledge-base/previews/#1619)

ID：`cherry-studio-app.animation.bottom-tab-loupe-shader` · source-verified · 原项目未运行

可拖拽液态玻璃放大镜滑过底部导航栏，沿透镜边缘产生光学折射畸变、微弱色散与高光镶边，左右保留 24 px 溢出画布避免光晕裁切。

适用：移动端主导航栏、工具栏分段指示器与光学浮镜。

不适用：低端 WebView 大量多层叠加实时模糊。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `905e795884ae`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
