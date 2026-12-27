# 原生动效迁移指南

两套组件分别用二维几何和原生布局描述运动。下表为分析与选型建议，原始数值按项目分开记录。浏览器演示均为独立重写。

| 需求 | 首选方案 | 何时改用已有案例 |
|---|---|---|
| 手指遮住当前读数 | [Fluid Slider（6201）](../../projects/fluid-slider-android/components/fluid-slider/README.md) 把抬升量与横向值拆开。抓住滑块时用水平增量，按在空白处先跳值。 | 分档选择看 [UI Moments（8105）](../../previews/ui-moments/README.md)，双端区间看 [Ghost Downloader 3（9106）](../../previews/ghost-downloader-3/README.md)。 |
| 轨道与读数要连成液滴 | [双圆液桥（6702）](../../projects/fluid-slider-android/animations/metaball-bridge/README.md) 用辅助圆和切线重建路径，随高度缩颈。 | 不要求连续连接时，保留普通滑条和悬浮提示即可，减少逐帧几何分配。 |
| 多页引导，下一步入口需要视觉提示 | [Paper Onboarding（7201）](../../projects/paper-onboarding/components/intro-pages/README.md) 先记录目标点，再扩色和改变页码。 | 需要持续拖动、速度吸附时看 [Embla Carousel（4701）](../../previews/embla-carousel/README.md)。从应用图标启动的扩散看 [DroidDeck（4615）](../../previews/droiddeck/README.md)。 |

## 迁移时保留什么

- **滑条**。将值域投影到有效行程。两个垂直时钟不能同时修改标签位置。在 Android View 里取消旧 Animator 后读取当前矩形，在 Compose 和 SwiftUI 中可由单个连续高度驱动 Canvas 或 Shape。示例的键盘与取消保护属于适配。
- **引导**。背景、点形、轨道、旧内容、新内容各有结束时点。可用一个进度源，也可独立计时。先定义谁负责销毁旧视图和提交新底色。将 iOS 约束换成屏幕位移前，应重新计算居中组的位置，切勿把约束常量直接当成每一个子元素的绝对位移。
- **减少动态**。保留读数、可识别的选中状态和文字反馈。仅把一个布尔值传给上游切页方法无法保证整页瞬时更新，需分别处理形状层、约束和内容。

## 验收与风险

1. 在气泡升到一半时松手，随后马上重新抓取，确认数字圆片和外圆始终同心。拖至两端检查数值夹取，再模拟取消。对照 [抬升规格](../../projects/fluid-slider-android/animations/bubble-lift/spec.json) 检查曲线。
2. 连续前进、回退、跨页。最后只留一个内容项，背景与当前页匹配，完成回调不能提交旧索引。分别对照[背景](../../projects/paper-onboarding/animations/point-flood/spec.json)、[页码](../../projects/paper-onboarding/animations/page-focus/spec.json)和[图文](../../projects/paper-onboarding/animations/content-exchange/spec.json)。
3. Android 实机检查临时对象及绘制耗时，iOS 实机检查图片解码、形状层缓存和布局开销。浏览器测试不覆盖原生渲染、触控仲裁或系统辅助功能。
