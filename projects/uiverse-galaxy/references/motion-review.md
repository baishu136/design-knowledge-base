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
| [linear() 弹簧反色滑动选项卡（7620）](../animations/spring-blend-tabs/README.md) | `adbd2adde0a2` | 相同 | 点击切换时白色滑块沿全仓唯一 CSS linear() 弹簧过冲曲线滑移，并通过 mix-blend-mode: difference 实现零双份 DOM 反色文字穿透。 |
| [纸飞机起飞与已发送变形按钮（7621）](../animations/paper-plane-send/README.md) | `adbd2adde0a2` | 相同 | 悬停旋转锥形光边与逐字波浪，激活后纸飞机加速拉起并拖出凝结尾迹，同时按钮文字下坠消散、勾号弹出切换「已发送」。 |
| [:has() 星海闪烁与流星按键（7622）](../animations/galaxy-starfield-button/README.md) | `adbd2adde0a2` | 相同 | 悬停/聚焦/锁定激活后呈现径向暖辉、26 颗闪烁星体阴影与双流星斜向划过；按压瞬时切换紫蓝星云色相。 |
| [双色分裂错峰 3D 翻轴按钮（7623）](../animations/split-3d-flip-button/README.md) | `adbd2adde0a2` | 相同 | 悬停或点击时左右两半幅分别绕内部 Z=-25px 轴心向相反方向翻转 90°，右半幅滞后 100 ms 形成紫黄机械翻牌韵律。 |
| [减动频闪轨迹球开关（7624）](../animations/reduced-motion-trail-switch/README.md) | `adbd2adde0a2` | 相同 | 开启态呈现 5 枚阶梯出现频闪残影轨迹球，关闭态小球聚拢微颤并升起 SVG <mask> 斜线截断运动图标。 |
| [加减号 3D 翻面圆形开关（7625）](../animations/plus-minus-3d-switch/README.md) | `adbd2adde0a2` | 相同 | 点击圆形开关时 clip-path 十字与一字在透视下绕 Y 轴 90° 交替翻面，并同步径向反转圆底明暗。 |
| [下载→环形进度→就绪变形胶囊（7626）](../animations/morph-download-pill/README.md) | `adbd2adde0a2` | 相同 | 激活 :has(:checked) 后胶囊收缩为圆环，释放轨道旋点并同步底部充能填充，结束后重新展开为绿框「已就绪」。 |
| [@property 旋转锥形流光边框输入框（7627）](../animations/conic-border-input/README.md) | `adbd2adde0a2` | 相同 | 聚焦或激活后利用全仓仅 2 份的 CSS @property --angle 声明驱动 conic-gradient 底边彩虹光带连续旋转。 |
| [SVG #goo 五路融球汇流加载器（7628）](../animations/goo-emitter-loader/README.md) | `adbd2adde0a2` | 相同 | 5 路错峰圆球沿水平轴穿过中心核，经真实 SVG feGaussianBlur + alpha 矩阵（18 -7）形成连续液态拉丝与吞吐膨大。 |
| [等轴测 3D 四方块循环滑移魔方（7629）](../animations/isometric-cube-slide/README.md) | `adbd2adde0a2` | 相同 | 在 rotateX(60deg) rotateZ(45deg) 等轴测坐标系下，4 组三面立柱方块沿网格通道以 800 ms 接力滑移永不相撞。 |
| [3D 透视自动翻页书本加载器（7630）](../animations/flip-book-loader/README.md) | `adbd2adde0a2` | 相同 | 在 perspective: 600px 的渐变书封之上，4 页文档围绕右侧装订脊错峰绕 Y 轴翻折，营造轻盈阅读等待隐喻。 |
| [四层霓虹星芒渐变遮罩追光加载器（7631）](../animations/neon-star-mask-loader/README.md) | `adbd2adde0a2` | 相同 | 4 层同心八角星轨挂载 SVG 高斯发光滤镜与垂直渐变 <mask>，蓝紫双层 stroke-dasharray 正反向错峰追光。 |
| [零 JS 发光玻璃指令搜索面板（7632）](../animations/command-glow-search/README.md) | `adbd2adde0a2` | 相同 | 全仓自动化评分最高（79 分）作品：融合双侧锥形旋转发光描边、斜向反光掠过、结果面板展开与弹性熔岩灯分类滑块。 |
| [单容器纯 CSS 金属通行证 3D 翻转（7633）](../animations/golden-pass-one-div/README.md) | `adbd2adde0a2` | 相同 | 仅靠单个元素双伪元素（::before / ::after）叠加多层金属光泽径向与线性渐变及齿孔遮罩，实现 3D 双面通行证 180° 翻转。 |
