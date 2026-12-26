# mihon 动画复核 · 2026-12-14

基线 [`4823ba69ca65`](https://github.com/mihonapp/mihon/tree/4823ba69ca65fa707fb89406f3a4c43c9e0053dd) · 复核 main [`2cf5477dd036`](https://github.com/mihonapp/mihon/tree/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637)。新快照按 Git 树校验 1505 个文件，复核所引文件的 SHA-256，根许可文本与基线一致。 [版本 0.21.3](https://github.com/mihonapp/mihon/blob/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637/app/build.gradle.kts)。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希和复核链接](motion-review.json) · [全部预览](../../../previews/mihon/README.md)。新增快照在排除测试、资源等路径后有 36 个新增或有变化的文本候选文件命中动效词，命中量不代表动画数量。

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [自适应面板锚点进出（2611）](../animations/adaptive-sheet/README.md) | `4823ba69ca65` | 有变化 | 新版窄屏改用 Material3 ModalBottomSheet 且跳过半展开，350 ms 仍见于宽屏淡入。旧版锚点模型仅适用基线。 |
| [交互驱动的按钮高度过渡（2612）](../animations/button-elevation/README.md) | `4823ba69ca65` | 相同 | 进入和移出须按交互类型区分，网页阴影近似平台 elevation。 |
| [持续旋转的确定进度（2613）](../animations/combined-progress/README.md) | `4823ba69ca65` | 相同 | 旋转周期有显式定义。进度补间与 Crossfade 仍委托依赖。 |
| [快滚条显隐与拖动（2614）](../animations/fast-scroller/README.md) | `4823ba69ca65` | 相同 | 补入 100 ms 采样窗口，位置继续跟手，平台淡出时长无固定值。 |
| [沉浸阅读控制层（2615）](../animations/reader-bars/README.md) | `4823ba69ca65` | 有变化 | 补充左侧和右侧章节条，滑移 200 ms 与淡入淡出 150 ms 并行。系统栏单独验证。 |
| [页面共享轴过渡（2616）](../animations/shared-axis-navigation/README.md) | `4823ba69ca65` | 路径变动 | 旧 Navigator.kt 路径在新快照消失。保留旧版共享轴示意，预测手势另见 2617，两者不互推默认时长。 |
| [双边预测返回与取消回落（2617）](../animations/predictive-back/README.md) | `2cf5477dd036` | 新增 | 离场页缩到手势对侧，随手指上下跟随。取消回满屏，提交则下落淡出并揭开背页。 |
| [笔记更新时淡入与自适应高度（2618）](../animations/notes-reflow/README.md) | `2cf5477dd036` | 新增 | 初次显示没有淡入。更新时先换内容再从透明淡入，同时改变占位高度。 |
| [多态波浪章节下载指示器（2619）](../animations/chapter-download-wavy/README.md) | `2cf5477dd036` | 新增 | 用同一圆环振幅零额外图标区分状态：排队态振幅 0（静止细环）、下载态振幅 0.6f（7 dp 波长波动），并支持确定进度与完成勾/重试四态切换。 |
| [导航矢量变形与三圆点波浪（2620）](../animations/nav-avd-morph/README.md) | `2cf5477dd036` | 新增 | 聚合三枚经典矢量动画：两段圆头胶囊反向旋转 ±45° 的 300 ms 折叠箭头、67 ms 阶梯错峰蓄力跳动的三圆点以及 300/600 ms 双轨过冲旋转导航图标。 |
