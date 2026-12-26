# 灵动刘海交互面板（9602）

`token-monitor.component.macos-notch-panel` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9602) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

附着于 macOS 硬件刘海（或无刘海屏幕顶部居中胶囊）的单壳多页实时监控面板，静默态双耳展示活跃声波/配额摘要，展开后在同一轮廓内切换 Home（总览+7 日柱图）、Limits（三列横向分页限额）与 Sessions 三页。

## 结构

单非激活顶层窗，内含统一路径底廓 `<svg class="edge-dock-shape">`（Liquid Glass 附着态含摄像头黑色渐变遮罩与 `0.75px` 玻璃镶边）、顶部三栏 `.notch-summary`（左耳/摄像头间隙/右耳）与展开主体 `.notch-body > .notch-panel`（`34px` 顶栏 + `176px` 三页区）。

## 参数

展开 640×240pt（受 `min(480, usableHeight*0.382)` 约束）、展开圆角 40.5pt / 凹弧 18pt、静默圆角 12pt / 凹弧 8pt、摄像头安全距 4pt、悬停微探头 +10×5pt、过冲画布余量 12%、阴影模糊 19.5pt / 下移 6.5pt；连续曲率控制点 k=0.32（展开）/ 0.448（静默）；Limits 每页 3 列超页露 64px 渐隐预览；近顶轮询 16ms、离开隐藏 100ms、Lethargy 滚动惯性滤波 250ms / 24pt。

## 交互状态

resting（鼠标穿透、显示双耳摘要或 5 柱声波、主体 `inert` 且停动画）→ peek（微探头）→ open（解除 `inert` 渐清晰展开）→ quietFullScreen / summaryDismissed；支持 black / vibrancy / liquid-glass / liquid-glass-clear 四外观。

## 输入、输出与状态

输入 payload（geometry/expanded/summary/panel/cells/motion/style/appearance）；桥接 reportNotchSize、reportMotionFrame、setNativeWave、onAnimate、onMotion；内部维护数字平滑表与 Lethargy 滚动惯性态。

## 反馈与生命周期

冷启动先透明静默测量再弹摘要防闪跳；单会话活跃时可选由原生活动层 `nativeWave` 接管声波实现零 Chromium 唤醒；静默数字用 `0–9` 竖条纯 `translateY` 滚动避免重光栅化。

## 框架无关迁移

统一路径拓扑（`notchCommands`）、双耳等宽对齐算法、Lethargy 惯性滚轮切页状态机与 `blur((1-p)*10px)` 渐清晰展开均可在 Web 顶部控制岛或 PWA 通知胶囊中零依赖重建。

## 最小用法（说明性片段，未编译）

```
const cmds = notchCommands(640, 240, true, true, 32, 1);
const frame = springState(elapsedSec, NOTCH_SPRINGS.open, initialVelocity);
```

## 限制

硬件刘海安全区探测、AppKit 局部横滑监听与原生遮罩属 macOS 专属；`< 640px` 窄屏需重排三列 Limits 内容。

## 源码

- [`src/electron/notch/geometry.js:9` — `NOTCH_METRICS.openWidth`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/geometry.js#L9)
- [`src/electron/notch/geometry.js:11` — `NOTCH_METRICS.openHeight`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/geometry.js#L11)
- [`src/electron/notch/geometry.js:12` — `NOTCH_METRICS.openRadius`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/geometry.js#L12)
- [`src/electron/notch/controller.js:46` — `NOTCH_SPRINGS.open`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/controller.js#L46)
- [`src/electron/notch/controller.js:31` — `SCROLL_GESTURE_GAP_MS`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/notch/controller.js#L31)
- [`src/electron/renderer/notch/renderer.js:13` — `NOTCH_GLASS_PROFILE`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/notch/renderer.js#L13)
- [`src/electron/renderer/notch/notch.css:124` — `.notch-body blur`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/notch/notch.css#L124)
- [`src/electron/renderer/notch/notch.css:139` — `--notch-spring`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/notch/notch.css#L139)
