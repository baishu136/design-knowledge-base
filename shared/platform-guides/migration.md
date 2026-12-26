# 平台迁移与验证

| 来源机制 | 可复用内容 | 必须重建的边界 |
|---|---|---|
| Reanimated | progress映射、Bezier、取消协议 | worklet/JS桥、native thread、测量、可访问树 |
| Compose |状态机、Insets规则、轨道并行 | remember/LaunchedEffect生命周期、dp/sp、Material动态色 |
| CSS/Motion |关键帧、data-state、origin | DOM focus/inert、Radix presence、Electron drag区 |
| [TinyGo / OLED](../../projects/lilt/architecture/overview.md) | 按键所有权、全局焦点、物理字宽换算、按需重画 | 检查反色支持、单色阈值、字体档位、低刷新下的积分与输入采样。Web 替代版另验读屏、动画偏好与取消手势。 |
| [CSS 单选组](../../projects/smooth-option-switcher/architecture/overview.md) | 方案与周期分离，选中指示器常驻，保留次级记忆 | 兄弟选择器作用域、表单提交、隐藏选项焦点、减少动态、动画中命中。原生端用状态与布局坐标替代 DOM。 |
| Skia | shader方程、uniform含义、时钟条件 |目标GPU/shader语言、DPR、色彩空间、编译缓存 |
| [纯 CSS 片段](../../projects/uiverse-galaxy/architecture/overview.md) | 伪类状态机、局部自定义属性、SVG `stroke-dashoffset` | 裸标签选择器隔离、隐藏控件键盘焦点、3D/循环减动降级、去除外部链接 |
| [Vanilla ESM / WAAPI](../../projects/ui-moments/architecture/overview.md) | 解析阻尼弹簧、1D/2D 橡皮筋、速度阈值状态机、Shadow DOM 隔离 | 去除画廊自动复位与 Geist 字体、宿主表单/键盘同步、第三方框架示例剥离 |
| [PySide6 / Qt Fluent](../../projects/ghost-downloader-3/architecture/overview.md) | 通知堆叠算法、分片进度补间、范围裁剪交互、不抢焦约束 | Win32 DWM/macOS NSVisualEffect/KWin 窗口句柄、`qfluentwidgets` 外部默认参数、多进程下载事件桥 |
| [Android Compose IME / AGSL](../../projects/cyime/architecture/overview.md) | 三态尺度切换、Hermite 压弹曲线、WCAG 4.5:1 自保玻璃、拖拽选字气泡 | InputMethodService 窗口生命周期、API 33+ AGSL 着色器降级、三星/系统模糊差异、排除 librime/ONNX 进程 |
| [零框架 Electron / Web 平台 API](../../projects/token-monitor/architecture/overview.md) | 四通道物理滚轮、闭式弹簧、40 行 FLIP 预算、Top-Layer 滚动条与 SVG 局部模糊 | macOS koffi/AppKit Liquid Glass 遮罩、Windows Direct2D HostBackdrop 与非激活点击、排除 SwiftUI Widget/TUI/官网 Commons Clause 资产 |

移植前核对target framework的spring求解参数、默认动画缩放和单位。不得假设RN point=CSS px=Android dp在所有DPI下物理相同。不要仅将width改成transform便宣称完全相同：width影响相邻布局，scale只缩放画面。

本轮环境有Node和JDK17，但未确认Android SDK/ADB、iOS开发环境及原生依赖。未执行原应用的安装脚本。Web 参考页已用无头 Chromium 单独检查。原生与Electron整应用运行留待受控宿主；按真实设备验证键盘、大字体、旋转、触屏/鼠标、高刷新与减少动态。

性能测量模板：设备/OS/刷新率/DPR + source commit +内容规模+手势步骤+工具及采样窗口+帧时间/丢帧/GPU/内存数据。静态风险只能标inferred，禁止把理论833ms换算当FPS测试。
