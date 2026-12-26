# 跨顶层叠层悬浮滚动条（9605）

`token-monitor.component.top-layer-overlay-scrollbar` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9605) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

在窄桌面窗与 Top-Layer `popover`/`dialog` 环境中替代挤占宽度的原生滚动条，提供不占布局空间、自动隐退、悬停加粗与指针捕获拖拽的 macOS 风格叠层悬浮滚动条。

## 结构

宿主容器加 `.tm-overlay-scroll`（`scrollbar-width: none`），按容器是否处于 Top-Layer 动态在匹配宿主（或独立 `popover="manual"` 层）挂载 `.tm-overlay-scrollbar-layer` > `.tm-overlay-scrollbar-track[data-axis="y|x"]` > `.tm-overlay-scrollbar-thumb`。

## 参数

轨宽 `TRACK_WIDTH = 10px`、内缩 `TRACK_INSET = 1px`、端隙 `END_GAP = 3px`、最短滑块 `MIN_THUMB = 20px`、静止淡隐延时 `HIDE_DELAY = 800ms`；轨道淡入淡出 `160ms ease`；滑块静默占轨宽 40%（alpha 0.28），悬停/拖拽 120ms 扩至 65%（alpha 0.52）；支持双轴交错避让与 RTL 修正。

## 交互状态

hidden（`opacity: 0`）、visible（滚动/悬停显现）、hovered（加粗提亮并暂停隐藏计时）、dragging（`setPointerCapture` 按比例拖动）、forced-colors（增加 `1px solid CanvasText` 边框）。

## 输入、输出与状态

`mount(win, surfaceKey)` 按表面预设批量接管，支持 `<script data-surfaces="...">` 自动挂载；纯几何函数 `thumbGeometry()` 与 `dragPosition()` 可独立单测；自动换算 `zoom`/`transform` 浮层坐标。

## 反馈与生命周期

监测祖先可见性与 `:popover-open` 状态并在退场后回收图层；使用 `AbortController` 与 `ResizeObserver` 统一解绑防内存泄漏；减弱动效关闭过渡。

## 框架无关迁移

100% 标准 DOM API，可直接封装为桌面 Web/Electron/Tauri 通用滚动条指令，尤其适合大量使用 `<dialog>` 与 `popover` 的透明界面。

## 最小用法（说明性片段，未编译）

```
TokenMonitorOverlayScrollbar.mount(window, "dashboard");
```

## 限制

不适合要求常驻固定导轨的传统数据网格或无需指针拖拽的纯移动端页面。

## 源码

- [`src/electron/renderer/overlayScrollbar.js:38` — `TRACK_WIDTH`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/overlayScrollbar.js#L38)
- [`src/electron/renderer/overlayScrollbar.js:39` — `TRACK_INSET`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/overlayScrollbar.js#L39)
- [`src/electron/renderer/overlayScrollbar.js:40` — `END_GAP`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/overlayScrollbar.js#L40)
- [`src/electron/renderer/overlayScrollbar.js:41` — `MIN_THUMB`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/overlayScrollbar.js#L41)
- [`src/electron/renderer/overlayScrollbar.js:42` — `HIDE_DELAY`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/overlayScrollbar.js#L42)
- [`src/electron/renderer/styles.css:159` — `.tm-overlay-scrollbar-layer.is-visible`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L159)
- [`src/electron/renderer/styles.css:164` — `.tm-overlay-scrollbar-thumb transition`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L164)
- [`src/electron/renderer/styles.css:181` — `.tm-overlay-scrollbar-thumb hover width`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/styles.css#L181)
