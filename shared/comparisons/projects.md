# 项目设计语言与迁移选择

本表是基于各项目固定版本的**分析总结**，不是多项目共享的官方设计规范。每列必须回到相应项目，不合并Token。

| 维度 | Cherry Mobile | Mihon | Cherry Desktop |
|---|---|---|---|
| 密度 | 触摸尺度与连续中性表面，局部紧凑文案 | 书库密集、阅读页沉浸 | 紧凑工具栏与多栏并排 |
| 导航 | Expo Drawer，宽窗列与文件pane让位 | Voyager与Material共享轴，传统View阅读器并存 | 应用Sidebar、资源栏、右侧Inspector |
| 主题 | mobile-owned Geist palette→语义→Uniwind | 主题预设/Monet/AMOLED→Material ColorScheme | cs providers→Shadcn→产品语义→Tailwind；运行时输入 |
| 动画节奏 | 菜单350/250ms；文本spring31.5/1/248 | 面板350ms；工具栏slide200/fade150 | 面板300ms；Dialog260/200ms；selector150/120ms |
| 反馈 | 默认按钮opacity；Android/Web switch直接状态切换 | 交互elevation、Material反馈 | hover/focus-visible/busy；键盘splitter |
| 动画组织 | shared value + worklet；原生presentation；Skia | Compose动画/协程；平台View绘制 | CSS presence、Motion、RAF三路径 |
| 性能手段 | loader后台停帧、shader缓存；Android native spinner | placement读滚动、collectLatest取消旧任务 | 拖动取消缓动、显式定位RAF可取消 |
| 主要风险 | 菜单宽高+blur、Shader填充率、原图纹理 | 多屏组合、嵌套滚动、图片解码 | width重排、背景流光重绘、帧数时长依赖刷新率 |
| 迁移难度（分析） | 原生sheet/Skia高，状态轨道中 | 颜色角色中，View阅读器与平台手势高 | CSS轨道低，Radix焦点/宿主IPC中高 |

选择：阅读内容使用Mihon的临时控制层；移动操作浮层参考Cherry Mobile的测量/退出门闩；桌面高密度信息工具参考Desktop的宽度协商与焦点策略。需要减少动态时先保留业务状态与导航能力，再缩短/取消轨道。

来源：[Mobile概述](../../projects/cherry-studio-app/design-language/overview.md)、[Mihon概述](../../projects/mihon/design-language/overview.md)、[Desktop概述](../../projects/cherry-studio/design-language/overview.md)及各自动画spec。以上性能只属静态风险，无测量排序。

## Smooth Option Switcher 对照

| 维度 | Web 参考页与迁移判断 |
|---|---|
| 风格和密度 | 395 × 52px 的演示轨道，把两个周期收成右半区预览。适合少量短选项。 |
| 导航和输入 | 两组原生单选，选中决定值。DroidDeck 的手柄焦点能独立于选中移动。页面切换另看 Mihon。 |
| 主题与组件 | 局部 CSS 直接声明，宿主负责重配。没有 Cherry 的主题提供层。四个输入共享兄弟选择器上下文。 |
| 节奏与缓动 | 同一条 cubic-bezier(0.34,0.96,0.6,0.99) 上的 100/300/500ms 轨道。部分 500ms 为上游还原，不能当成全局规范。 |
| 反馈与性能 | 纯 CSS 常驻指示器。主层平移，次层改 left。预览位置、间距和层叠变化需测布局和命中。 |
| 迁移难度 | Web 等分轨道较低。原生端需重建键盘、焦点、选中语义与交接，难度中等。快速反向优先检查点击区域。 |

依据见[交互](../../projects/smooth-option-switcher/interactions/overview.md)、[实测](../../projects/smooth-option-switcher/references/browser-checks.md)及[许可边界](../../projects/smooth-option-switcher/LICENSE-NOTES.md)。

## Lilt 对照

| 维度 | Lilt 与其他参考的选择 |
|---|---|
| 风格、密度 | 128×64 基准和单色轮廓，尾值位置可复用为等待点。多列工具区仍看 Cherry Desktop。 |
| 导航 | 方向键、焦点祖先、模态层栈。适合遥控器或 MCU。DroidDeck 还需处理手柄与窗口间交接。 |
| 主题 | CurrentTheme 把位图资源和逻辑尺寸一起提供。相较 Mihon 主题预设，优先检查实际字形和反色能力。 |
| 节奏与缓动 | 光标前后缘的指数响应不同，行位移用阻尼弹簧。与 Smooth Option Switcher 的固定时长 CSS 曲线分开建模。 |
| 反馈与抽象 | ListItem 复用尾件，Control 抽取异步回调。按住、释放、取消与重复分别处理。 |
| 性能与迁移 | 事件驱动重绘、活动值调度、隐藏完全覆盖的旧页。数值轨道易迁移，面板刷新、实体键重复、帧锁与字库适配代价较高。 |

参见 [Lilt 设计语言](../../projects/lilt/design-language/overview.md)、[调度机制](../../projects/lilt/architecture/overview.md)和[输入](../../projects/lilt/interactions/overview.md)。

## DroidDeck 对照

| 维度 | DroidDeck | 与现有项目的区别/选择 |
|---|---|---|
| 风格/密度 | 游戏内容、鲜明动作渐变与手柄焦点；含浅色预设 | 相比Cherry中性动作更突出；不是全应用都黑底 |
| 导航 | side/bottom由调用方选择，另有双屏会话 | 比Mihon更多控制器焦点/跨窗口策略；不可仅凭600dp归类 |
| 主题架构 | Palette→darkColorScheme映射；动态HSV与对比度校正 | 相比Mihon的Material/Monet，更多自有动态算法；构造名不表示只能深色 |
| 动画节奏 | 不同物理弹簧、多边延迟、内容错峰 | 不套用Mobile350ms菜单或Desktop300ms面板作为通用时长 |
| 缓动 | Motion.tw(.2,.8,.2,1)；FocusGlide手写数值积分 | Compose spring参数为dampingRatio，而RN物理damping不是同单位 |
| 交互反馈 | 按压.955/hot1.02、窗口级滑移ring、A/B/LB/RB | 手柄密集界面优先参考DroidDeck；触摸阅读控制优先Mihon |
| 抽象方式 | FocusGlideHost/Window、Motion、SharedMotion和Hero状态层 | 不同于Radix Presence的DOM生命周期；跨窗口坐标必须匹配 |
| 性能策略 | 4ms积分子步、Path复用、RGB3度量化 | 数值稳定措施不等于GPU/FPS指标；CardDetailHost显式Offscreen有成本 |
| 迁移难度 | 参数/数学模型中，窗口焦点与会话交接高 | 最先抽单边弹簧与覆盖回调，后接目标框架输入和焦点生命周期 |
| 许可 | GPL-3.0 | 不与Cherry的AGPL或Mihon的Apache标签混用 |

来源：[DroidDeck概述](../../projects/droiddeck/design-language/overview.md)、[焦点环](../../projects/droiddeck/animations/focus-glide/spec.json)、[布局](../../projects/droiddeck/design-language/layout.md)、[主题](../../projects/droiddeck/design-language/colors.md)。

## Uiverse Galaxy、UI Moments、Ghost Downloader 3、CyIME 与 Token Monitor 对照

| 维度 | Uiverse Galaxy | UI Moments | Ghost Downloader 3 | CyIME | Token Monitor |
|---|---|---|---|---|---|
| 平台与形态 | Web 纯 HTML/CSS 社区片段库（3,802 份） | Web 无彩极简交互图鉴（36 原创控件 + 18 加载器） | Windows/macOS/Linux Qt Fluent 下载工作台 | Android 多形态离线中文输入法（Compose + 原生覆盖层） | macOS/Windows/Linux 多形态零框架 Electron 监控台（小组件/Dashboard/Edge Dock/Notch） |
| 主题与色彩 | 无全局主题，片段内局部 `--*` 与硬编码色值 | 全站无彩黑白灰阶 + 11px 等宽参数刻度 | 跟随系统强调色 + 三端原生模糊材质（Mica/Acrylic/NSVisualEffect） | 12 预设 + 8 级动态对比度 + WCAG 4.5:1 自保玻璃与 AGSL 液态透镜 | 去色相光学玻璃（Light `#ffffff` / Dark `#121212`）+ 5 槽可定制接口色与 Rec.601 亮度自动翻转 |
| 动画组织 | 零 JS 纯 CSS 状态机（`:checked`/`:focus-visible`/伪元素/SVG `stroke-dashoffset`） | 共享解析阻尼弹簧 + 1D/2D 橡皮筋 + WAAPI/CSS 关键帧 | Qt `QPropertyAnimation`/`QVariantAnimation`/`QTimer` + 外部 Fluent 依赖 | `CyMotion` 集中编排 + Hermite 查表 + `withFrameNanos` 光网与弹簧 | 四通道二阶物理数字滚轮 + 闭式解析弹簧（Notch/Edge Dock）+ WAAPI FLIP + Canvas 2D 波导光束 |
| 关键边界 | 裸标签污染、311+ 隐藏输入、极缺减动规则 | 排除 Geist OFL-1.1 与 Astryx/Fluent 第三方示例 | 外部 `qfluentwidgets` 参数为 `null`；桌面与 `android/` 分离 | AGSL 限 API 33+；严禁复用商标/包名及 CC-BY-NC 模型 | 原生桥接（macOS Liquid Glass / Win Direct2D）强绑 OS；排除厂商商标、Basil CC-BY-4.0 与官网 Commons Clause 资产 |
| 许可 | MIT（另建议署名社区作者） | MIT（原创核心；第三方与字体独立许可） | GPL-3.0（桌面主线） | GPL-3.0（另附 TRADEMARKS 与模型许可） | MIT（桌面主体；第三方图标、字体与官网光效独立边界） |

来源：[Uiverse Galaxy 概述](../../projects/uiverse-galaxy/design-language/overview.md)、[UI Moments 概述](../../projects/ui-moments/design-language/overview.md)、[Ghost Downloader 3 概述](../../projects/ghost-downloader-3/design-language/overview.md)、[CyIME 概述](../../projects/cyime/design-language/overview.md)、[Token Monitor 概述](../../projects/token-monitor/design-language/overview.md)。
