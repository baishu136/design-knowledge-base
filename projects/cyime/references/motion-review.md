# cyime 动画复核 · 2026-12-26

基线 [`d989f28c0360`](https://github.com/Cyletix/CyIME/tree/d989f28c0360387ee625e99d62989c4d8768835c) · 复核 main [`d989f28c0360`](https://github.com/Cyletix/CyIME/tree/d989f28c0360387ee625e99d62989c4d8768835c)。首次建档即以固定提交按 Git 树校验全部 3,779 个文件；未显式传入 easing/damping 的 Compose 默认参数保持 null。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [按键实测 Hermite 压弹与方形粒子炫光（9811）](../animations/keycap-hermite-press-glow/README.md) | `d989f28c0360` | 相同 | 复现 235 ms 15 帧实测 Hermite 压弹（最低 0.667、超调 1.052）与 500 ms 四象限旋转方片及 180 ms 松手底光淡出。 |
| [键缝最短路光网脉冲与多态交互波纹（9812）](../animations/key-gap-light-network-pulse/README.md) | `d989f28c0360` | 相同 | 复现 200 ms 键缝最短路脉冲、260 ms 回车全盘横扫与 5 级硬边拖尾，不含 Android 物理多点触控采集。 |
| [长按胶囊弹簧展开与跟手圆盘高亮（9813）](../animations/choice-bubble-spring-reveal-and-highlight/README.md) | `d989f28c0360` | 相同 | 复现 0.8/800 胶囊弹簧展开、0.7/1000 高亮圆盘弹簧追踪与 60 ms 滞留 + 90 ms 淡出，不含原生 Overlay Window。 |
| [分体键盘吸合双半拉伸与合拢回弹（9814）](../animations/split-keyboard-join-spring/README.md) | `d989f28c0360` | 相同 | 复现分体键盘 0.64/480 弹簧合拢、8% 吸合门槛与合拢后 12% 轻压回弹；未显式配置 duration_ms 保持 null。 |
| [悬浮锁边双弧扫掠、拒拖抖动与贴底停靠（9815）](../animations/floating-lock-sweep-and-nudge/README.md) | `d989f28c0360` | 相同 | 复现 1000 ms 锁边 / 500 ms 解锁对称双弧扫掠与 360 ms 三周期正弦阻尼拒拖横抖，Web 容器替代 WindowManager 坐标。 |
| [空格语音双锁磁吸与底栏蓄力选字（9816）](../animations/space-voice-lock-and-bottom-lift-charge/README.md) | `d989f28c0360` | 相同 | 复现 0.62/520 双锁浮出、0.55/700 1.12× 磁吸、110/380 ms 闪环与 1000 ms FastOutLinearIn 底栏蓄力 + 0.45 鼓弹。 |
| [候选栏橡皮筋、高摩擦惯性与面板向下揭幕（9817）](../animations/candidate-rubberband-and-panel-curtain/README.md) | `d989f28c0360` | 相同 | 复现 0.5× 尽头橡皮筋阻尼、150 ms 回弹与 240 ms 强调减速揭幕 / 180 ms 收起即时放行触摸，不含真实 Rime 引擎。 |
| [自适应帧率键盘背景慢速运镜（9818）](../animations/keyboard-background-motion/README.md) | `d989f28c0360` | 相同 | 键盘壁纸在 1.0–1.12× 之间平滑放大、平移或三段轮播；依据最远角点移速自适应调整 50–400 ms 帧间隔以大幅省电。 |
| [32 频段梅尔镜像声带波形（9819）](../animations/sound-ribbon-spectrum/README.md) | `d989f28c0360` | 相同 | 32 段对数梅尔频谱插值为 128 点水平镜像丝带波形，左低频右高频，快攻（32）慢放（7）包络让语音轮廓稳定可读。 |
