# uiverse-galaxy 动画复核 · 2026-12-26

基线 [`adbd2adde0a2`](https://github.com/uiverse-io/galaxy/tree/adbd2adde0a299a3956ea288fb444ec01891ca41) · 复核 main [`adbd2adde0a2`](https://github.com/uiverse-io/galaxy/tree/adbd2adde0a299a3956ea288fb444ec01891ca41)。首次建档即以固定提交按 Git 树校验全部 3,804 个文件，精选 7 组无外链纯 CSS 动效。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [3D 按钮三层非对称抬升与瞬时按压（7611）](../animations/pushable-depth-press/README.md) | `adbd2adde0a2` | 相同 | 保留三段不同时长与过冲曲线（悬停 250 ms、按压 34 ms、复位 600 ms），将原片段顶层裸标签样式隔离在组件命名空间内。 |
| [胶囊开关弹性过冲滑移与双图标互换（7612）](../animations/bubble-toggle-overshoot/README.md) | `adbd2adde0a2` | 相同 | 保留 200 ms cubic-bezier(0.27,0.2,0.25,1.51) 滑块过冲与拖尾短线，将原 display:none 改为视觉隐藏以保留键盘聚焦。 |
| [逐字波浪浮动标签与中心双向展开下划线（7613）](../animations/wave-label-underline-reveal/README.md) | `adbd2adde0a2` | 相同 | 保留 50 ms×index 字母阶梯延迟与中心双线 200 ms 展开，固定本地输入交互，无外部依赖。 |
| [3D 透视 Y 轴 180° 双面翻转（7614）](../animations/card-3d-y-flip/README.md) | `adbd2adde0a2` | 相同 | 保留 1000 px 透视与 800 ms Y 轴 180° 翻转，补齐点击/键盘翻转、背面 inert 隔离与减动静态切换。 |
| [非对称 SVG 路径描边与波纹扩散（7615）](../animations/checkbox-stroke-ripple/README.md) | `adbd2adde0a2` | 相同 | 保留 400 ms 勾选 / 200 ms 取消非对称 SVG 描边与 1500 ms 外圈波纹（scale 20），补齐 :focus-visible 与紧凑波纹开关。 |
| [回拉过冲弹性气泡弹出（7616）](../animations/tooltip-elastic-popup/README.md) | `adbd2adde0a2` | 相同 | 保留 300 ms cubic-bezier(0.68,-0.55,0.27,1.55) 回拉过冲弹出，改用原生按钮 + 纯 transform/opacity 并补 Esc 关闭。 |
| [双色块对角追逐四象限加载器（7617）](../animations/dual-block-chase-loader/README.md) | `adbd2adde0a2` | 相同 | 保留 2.4 s 双色块对角追逐周期与 cubic-bezier(0,0,0.24,1.21) 过冲，补齐暂停与 reduced-motion 静态显示。 |
| [虹彩 3D 水晶四棱锥（7618）](../animations/crystal-pyramid-3d/README.md) | `adbd2adde0a2` | 相同 | 4 片 clip-path 等腰三角面以 rotateX/Z 折出中空四棱锥，4 s 连续 Y 轴自旋并投射底部柔光模糊阴影。 |
| [Gooey 液态融球加载环（7619）](../animations/gooey-liquid-ring/README.md) | `adbd2adde0a2` | 相同 | 同心双差速圆弧（10 s / 3 s）挂载真实 SVG 高斯模糊 + 透明阈值矩阵滤镜，产生液态拉丝与融断环动效。 |
