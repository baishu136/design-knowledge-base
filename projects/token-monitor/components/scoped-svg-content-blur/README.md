# 顶层浮层局部 SVG 高斯模糊遮罩（9606）

`token-monitor.component.scoped-svg-content-blur` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9606) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

在启用原生透明玻璃的 Electron 桌面窗中，按活跃 Top-Layer 浮层（下拉菜单、抽屉、帮助气泡等）矩形并集动态生成 SVG 滤镜，仅对被浮层遮挡的下层页面源区域施加精确局部高斯模糊，解决嵌套 Top-Layer 无法独立 `backdrop-filter` 与整窗模糊耗尽 GPU 的痛点。

## 结构

在 `document.body` 注入不可见 `<svg class="content-blur-definitions" aria-hidden="true">`，为每个被遮挡源节点维护唯一 `<filter id="content-blur-N">`（管线：`feGaussianBlur` → 按浮层 `opacity` 设 `flood-opacity` 的 `feFlood` + `feMerge` → 互补 `feComposite(out/in)` → `feComposite(arithmetic, k2:1, k3:1)`），写入 `--content-blur-filter`。

## 参数

高斯标准差 `stdDeviation = 6`（`sRGB`）、边缘防黑晕外扩 `18px`（`3 × stdDeviation`）、局部坐标 `0.01px` 精度缓存防重复建 DOM；监听 17 类顶层浮层选择器。

## 交互状态

idle（无活跃浮层时彻底断开 Observer 并卸载 `<filter>` 零空闲开销）、active（捕获阶段 `beforetoggle` 入栈，退场由 `:popover-open`/`:modal` 完整包裹退出过渡）、disabled（页面隐藏、`native-reduced-transparency` 或 `native-material-opaque` 时停用释放）。

## 输入、输出与状态

`TokenMonitorContentBlur.create({ document, window, root })` 返回 `{ dispose }` 并自动绑定 `pagehide` 清理。

## 反馈与生命周期

`isAnimating()` 仅追踪有限时长（`endTime !== Infinity`）WAAPI 动画，刻意忽略无限旋转 Loading 图标防止静止菜单期间空转 rAF 耗电。

## 框架无关迁移

标准 SVG 滤镜 + DOM API，可直接迁入任意使用 Top-Layer `<dialog>`/`popover` 的现代 Web 应用，实现“嵌套弹窗逐层模糊下层且自身保持锐利”。

## 最小用法（说明性片段，未编译）

```
const blurCtrl = TokenMonitorContentBlur.create({ document, window, root: document.getElementById("dashShell") });
```

## 限制

仅模糊页面内 DOM 内容，不能替代 OS 原生材质模糊窗口背后其他桌面应用；透明降级模式必须主动关闭。

## 源码

- [`src/electron/renderer/contentBlur.js:108` — `feGaussianBlur stdDeviation=6`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/contentBlur.js#L108)
- [`src/electron/renderer/contentBlur.js:119` — `feComposite arithmetic`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/contentBlur.js#L119)
- [`src/electron/renderer/contentBlur.js:173` — `beforetoggle listener`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/contentBlur.js#L173)
