# HandwritingCanvas 双墨迹压感手写板（9505）

`cyime.component.dual-ink-handwriting-canvas` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9505) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

支持中/英/日连写、叠写、LaTeX 公式手写与 S Pen 压感书写/橡皮擦，支持半屏与全屏透明书写层平滑切换。

## 结构

Compose Canvas 调用 renderStrokes + 左上不拦笔语言胶囊 + 右上公式/五十音开关 + 自适应 FormulaPreviewBand + 底/侧功能键。

## 参数

手指笔宽 3.5dp（含柔肩+高光内心）；S Pen 基准 3.4dp，压感系数 0.62+0.72*p，一阶滤波 0.6*prev+0.4*curr，每段二次贝塞尔 3 细分；透明纸自动加反色护底；并排上限 12 字。

## 交互状态

半屏书写、全屏展开过渡（240/180ms）、手指/S Pen 压感、笔侧键橡皮擦、公式预览、日语点按直出、缺模型下载引导。

## 输入、输出与状态

HandwritingKeyboardLayout(onKeyPress, onRecognition, onPreview, language, expanded)；纯绘制 renderStrokes(...)。

## 反馈与生命周期

推理在后台线程经 Mutex 串行边写边预览；收起键盘后延迟 30s 才卸载模型避免频繁冷启动；三星设备同步按笔速合成书写声。

## 框架无关迁移

区分手指与压感笔两套描边策略：压感笔须先做压力低通滤波再二次贝塞尔细分消锯齿；透明底纸加细反色护底、实色底去描边。

## 最小用法（说明性片段，未编译）

```
Canvas(Modifier.fillMaxSize()) { renderStrokes(strokes, currentStroke, inkColor, transparentPaper = true) }
```

## 限制

无 ONNX 推理后端的纯展示页面或矢量插画级多混色压感笔刷。

## 源码

- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/HandwritingKeyboardLayout.kt:126` — `HandwritingKeyboardLayout`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/HandwritingKeyboardLayout.kt#L126)
- [`app/src/main/java/com/kingzcheung/xime/handwriting/StrokeRenderer.kt:33` — `sPenWidthFactor`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/handwriting/StrokeRenderer.kt#L33)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardPanelMotion.kt:20` — `rememberHandwritingExpansion`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardPanelMotion.kt#L20)
