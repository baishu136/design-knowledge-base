"""Supplemental sources are pinned per motion. Never rewrite a project's historical baseline."""
import json, hashlib, re
from build import ROOT, WORK, DATE, source, animation, dump, write, text_file
from previews import CODES

REVIEW = WORK/'source-repositories/review-20261214'
PHONE, DESK = 'cherry-studio-app', 'cherry-studio'
M, D = 'mihon', 'droiddeck'
UI = 'app/src/main/java/com/droiddeck/launcher/ui/'
MOBILE = 'src/frontend/'
TOKENS = 'packages/ui/src/motion.ts'
GESTURE = 'core/navigation/src/main/kotlin/mihon/core/navigation/PredictiveBackNavEntryDecorator.kt'
NOTES = 'app/src/main/java/eu/kanade/presentation/manga/components/MangaNotesDisplay.kt'
SEARCH = 'src/renderer/components/CollapsibleSearchBar.tsx'
RING = MOBILE+'appShell/cloud/CloudAvatarRing.tsx'
ICON = MOBILE+'features/chat/components/ChatWorkspace/components/ActionIconMorph.tsx'
EASE = [.42,0,.2,1]

def add(p, slug, title, kind, locators, **kwargs):
    refs = [source(p, path, symbol, needle) for path, symbol, needle in locators]
    animation(p,slug,title,kind,refs,**kwargs)
    spec = p['animations'][-1][1]
    spec.update(source_commit=p['commit'],review_date=DATE)
    if slug=='predictive-back':spec['dependencies']=['Kotlin','Jetpack Compose','AndroidX Navigation 3','NavigationEvent']
    if slug=='notes-reflow':spec['dependencies']=['Kotlin','Jetpack Compose','RichText','Animatable']
    if slug=='avatar-quota':spec['dependencies']=['React Native 0.88.1','Reanimated 4.7.1','react-native-svg 15.16.0']
    if slug=='search-reveal':spec['dependencies']=['React ^19.3.1','motion ^12.42.0','CSS container units']
    if slug=='step-out':spec['dependencies']=['Kotlin','Jetpack Compose BOM 2024.02.00','Compose Canvas','Material3']
    links={'cursor-leap':'page-stack','predictive-back':'shared-axis-navigation','notes-reflow':'reader-bars',
           'step-out':'lift-sheet','icon-swap':'rotating-text','avatar-quota':'foil-loader','search-reveal':'resource-pane',
           'bottom-tab-loupe-shader':'foil-loader','dot-matrix-loaders':'rotating-text',
           'chapter-download-wavy':'combined-progress','nav-avd-morph':'reader-bars',
           'browser-cursor-spring':'composer-dock','painting-skeleton-reveal':'heatmap-entry',
           'frost-freeze-thaw':'session-activity','empty-library-coin-ripple':'logo-throbber',
           'drop-sheet':'lift-sheet','flight-dot-hop':'page-flood'}
    spec['related_resources']=[p['id']+'.animation.'+links[slug]]
    return spec

def phone(p):
    add(p,'icon-swap','固定槽位的图标替换弹簧','spring',
        [(ICON,'ActionIconMorph','function ActionIconMorph'),(ICON,'ActionIconGlyph','function ActionIconGlyph'),(TOKENS,'spring.morph','morph: { damping:')],
        effect='外框与命中区固定，替换字形从 85% 弹入。透明度封顶后，大小仍可越过 100%。',
        trigger='首次挂载之后 iconKey 改变',start={'scale':.85,'alpha':0},end={'scale':1,'alpha':1},
        timing={'spring':{'stiffness':320,'damping':24,'mass':.85}},
        properties={'scale_base':.85,'scale_gain':.15,'alpha':'clamp(progress,0,1)'},
        sequence=['同 key 只更新子节点','新 key 替换整枚 glyph，进度归零','一次弹簧同步透明度和缩放'],
        mechanism='图标槽常驻，子节点以 key 为生命周期边界。第一次呈现直接显示。分析上，欠阻尼让确认态有轻微越冲，而 clamp 保护透明度的合法域。迁移时用一个进度同时写两条绘制属性，避免按钮重新量宽。',
        interrupt='useLayoutEffect 清理时取消旧动画。连续换 key 重新开始，新图标无需等待旧图标退出。',
        accessibility='useReducedMotion 与 ReduceMotion.System 两层检查。保留按钮本身的可访问名称。',
        performance='UI 线程共享值驱动变换，无逐帧改布局的需求。高频 key 抖动仍会反复挂载图标。',
        use='复制成功、收藏或发送状态在同一个操作位切换。',avoid='需要两幅图形路径逐点变形，或首次加载就必须播放。')
    add(p,'avatar-quota','头像描边闪光与额度弧交接','progress',
        [(RING,'CloudAvatarRing','function CloudAvatarRing'),(RING,'glintProps','const glintProps'),(TOKENS,'duration.slow','slow: 350'),(TOKENS,'easing.inOut','inOut: Easing')],
        effect='装饰环上短高光只掠过一次。数据到达后装饰层淡去，同一圈线退到剩余额度。',
        trigger='active 进入，随后 ratio 在未定义和已知值之间变化',start={'fraction':1,'quota_alpha':0},end={'fraction':'ratio ?? 1','quota_alpha':'ratio 是否已定义'},
        timing={'duration_ms':{'morph':350,'glint':700},'easing':{'cubic':EASE},'repeat':'每次激活一次'},
        properties={'size_default':44,'stroke_width':2,'radius_inset':1.5,'rotation_deg':-90,'glint_length':3,'glint_alpha_gain':.9,'glint_start':.6,'glint_travel':.56},
        sequence=['激活时 g 从 0 到 1','ratio 改变启动独立 350 ms 轨道，可能打断闪光的可见性','fraction 为 0 隐藏弧线端帽'],
        mechanism='圆周 C=2π(size/2−1.5)。高光偏移 −C(0.6+0.56g)，强度 0.9 sin(πg)。数据层透明度 q 与装饰层 1−q 互补，进度弧偏移 C(1−fraction)。分析上，共用圆心可避免换层时边缘跳动。Web 可用 SVG dashoffset 并分离装饰和数据分组。',
        interrupt='失活后直接采用最新比例。切换 active 时清理并重置高光，更新比例本身不重播高光。',
        accessibility='原环 aria-hidden 且不接收触摸，未看到局部减动判断。建议在独立文本中提供剩余额度。',
        performance='两组 SVG 叠绘且会重绘描边。固定圆周，离屏停止效果，避免每帧重新解码装饰图。',
        use='订阅额度异步到达，头像保留。',avoid='精确读数仅靠细描边表达，或输入比例未归一化。')
    add(p,'bottom-tab-loupe-shader','底部标签栏液态玻璃放大镜 Shader','shader',
        [('packages/ui/src/components/bottom-tab-bar/bottom-tab-bar-lens-frame/bottom-tab-bar-loupe-shader.ts','LOUPE_CANVAS_BLEED_X','LOUPE_CANVAS_BLEED_X = 24')],
        effect='可拖拽液态玻璃放大镜滑过底部导航栏，沿透镜边缘产生光学折射畸变、微弱色散与高光镶边，左右保留 24 px 溢出画布避免光晕裁切。',
        trigger='拖动滑镜或点击任意导航项，观察镜面惯性追踪与 WebGL2 折射/色散边缘。',
        start={'tab':0},end={'tab':'selected'},
        timing={'duration_ms':None,'easing':None},
        properties={'canvas_bleed_x_px':24},
        sequence=['指针拖拽或切换标签触发目标槽位更新','实时片元着色器沿胶囊 SDF 计算法线与 RGB 折射偏移','停靠时收拢速度高光并保持清晰字形'],
        mechanism='上游使用 Skia SkSL RuntimeShader 对底部图标纹理做实时采样畸变，本库用 WebGL2 GLSL ES 3.00 独立重建胶囊透镜折射与 RGB 色散（无 GPU 自动回退 Canvas 2D）。',
        interrupt='拖拽随时接管透镜位置并阻尼吸附至最近导航槽。',
        accessibility='保留原生 tablist/tab 键盘聚焦与 aria-selected，减动模式下透镜无延迟直达。',
        performance='单张全宽低高画布片元着色，成本可控；隐藏页停帧。',
        use='移动端主导航栏、工具栏分段指示器与光学浮镜。',avoid='低端 WebView 大量多层叠加实时模糊。')
    add(p,'dot-matrix-loaders','5×5 程序化点阵加载器','loading',
        [('packages/ui/src/components/loading/dot-matrix-square-19.tsx','CYCLE_DURATION_MS','CYCLE_DURATION_MS = 1700'),
         ('packages/ui/src/components/loading/dot-matrix-square-20.tsx','CYCLE_DURATION_MS','CYCLE_DURATION_MS = 1600'),
         ('packages/ui/src/components/loading/prism-sweep.tsx','CYCLE_DURATION_MS','CYCLE_DURATION_MS = 1400')],
        effect='三套 5×5 点阵数学波形循环：Square19（1700 ms Lissajous 轨迹）、Square20（1600 ms 周界扭转）与 PrismSweep（1400 ms 对角棱镜扫光）。',
        trigger='切换波形模式或暂停播放，对比单套网格下的不同相位场函数。',
        start={'phase':0},end={'phase':1},
        timing={'duration_ms':{'square19':1700,'square20':1600,'prism':1400},'repeat':'infinite'},
        properties={'grid':'5x5'},
        sequence=['按归一化周期相位计算 25 个点的亮度与半径','在固定画布内单次批量绘制无 DOM 抖动'],
        mechanism='仅通过三角函数与距离场驱动 25 个像素格亮度，零图片资源且极易适配深浅主题。',
        interrupt='随时切换模式立即平滑按当前时钟相位求值。',
        accessibility='补充 role="status" 与暂停按钮，减动模式下展示静止代表帧。',
        performance='单层 Canvas 25 个圆点，CPU 占用极低。',
        use='AI 思考状态、微型工具指示与硬件风格加载态。',avoid='需要精确完成百分比的传输任务。')

def mihon(p):
    add(p,'predictive-back','双边预测返回与取消回落','gesture-navigation',
        [(GESTURE,s,'fun '+s+'(') for s in ('predictiveBackPop','settle')] +
        [(GESTURE,'applyClosingMotion','fun GraphicsLayerScope.applyClosingMotion('),(GESTURE,'PredictiveBack','private fun PredictiveBack('),(GESTURE,'drawScrim','fun DrawScope.drawScrim(')],
        effect='离场页缩到手势对侧，随手指上下跟随。取消回满屏，提交则下落淡出并揭开背页。',
        trigger='导航进入 InProgress 且当前页面是进入或退出目标。结束按 navigator.current 是否变化分流。',
        start={'scale':1,'offset_y_dp':0,'alpha':1},end={'commit':'alpha=0，转场卸载','cancel':'进度归零，清空事件'},
        timing={'duration_ms':{'commit':250,'scrim':233,'cancel_base':1000,'fade_end':125},'delay_ms':{'fade':25},
            'easing':{'gesture':[.1,.1,0,1],'commit':'linear clock, drop=1−(1−t)^3.4','scrim':'(1−cos(πt))/2','cancel':None}},
        properties={'min_scale':.85,'margin_dp':8,'drop_dp':115,'drop_power':3.4,'dark_scrim':.8,'light_scrim':.2,'corner':'系统左上圆角，API <31 或无数据取 0'},
        sequence=['双页留存，只有离场页变形','取消按截断后的 p×1000 ms 回零，可提前结束','提交后 25–125 ms 透明度下降，233 ms 遮罩清空，250 ms 位移结束'],
        mechanism='令 q 为进度 p 经手势曲线的结果，s=1−0.15q。以中心缩放，左缘手势向右平移 W(1−s)/2−8dp×q，右缘取反。局部圆角取系统半径×q/s，抵消缩放。背页最大遮罩按背景亮度 <0.5 分档。分析上，先减小前景再移走可在松手前预告目的地，取消时无需重载背页。',
        gesture='竖向取 r=min(2|dy|/H,1)，偏移为 sign(dy)×(1−(1−r)²)×max(0,H(1−s)/2−8dp)。上游使用系统进度和路由结果，无本地提交阈值。',
        interrupt='新手势取消 ending Job 并 reset。提交后退出页停在不可见状态直到被移除，取消时受 NavDisplay 实际结束约束。',
        accessibility='该装饰器未单列减动分支。建议保留系统返回与按钮替代，减动下直接换页。',
        performance='graphicsLayer 明确使用 Offscreen 将整页作为一张图合成，可能增加全屏纹理和双页内存。优先检查长列表与大图，取消后释放离场层。',
        use='有真实返回栈、可提前绘制上一页的阅读界面。',avoid='根页面、上页含敏感内容或双页合成代价过高。')
    add(p,'notes-reflow','笔记更新时淡入与自适应高度','content-change',[(NOTES,'MangaNotesDisplay','fun MangaNotesDisplay('),(NOTES,'FADE_TIME','val FADE_TIME')],
        effect='初次显示没有淡入。更新时先换内容再从透明淡入，同时改变占位高度。',
        trigger='LaunchedEffect(content) 的内容键变化',start={'first_alpha':1,'update_alpha':0},end={'alpha':1,'size':'新内容测量值'},
        timing={'duration_ms':{'fade':500,'size':None},'easing':{'fade':'tween 默认，未展开','size':None}},properties={'animate_size_after_first':True},
        mechanism='setMarkdown 先于首帧门控。第一次只设置 contentUpdatedOnce，之后使用 snapTo(0) 与 animateTo(1)。animateContentSize 作用于 RichText，尺寸与透明度并行。分析上，只有新内容淡入，没有旧文与新文叠字。移植时保留父容器，由新排版决定目标高度。',
        interrupt='相同内容键不重启。新内容取消上一个 LaunchedEffect，透明度再次从 0 起，尺寸跟新测量值。',
        accessibility='保留 SelectionContainer，未见局部减动分支。建议减动时直达终值，不打断读屏焦点。',
        performance='改变高度会重新布局相邻项，解析 Markdown 也有开销。避免把每个流式字符当一轮完整更新。',
        use='手动保存后的说明、备注替换。',avoid='逐字流式输出或旧内容必须保留可读的对比视图。')
    add(p,'chapter-download-wavy','多态波浪章节下载指示器','loading',
        [('app/src/main/java/eu/kanade/presentation/manga/components/ChapterDownloadIndicator.kt','INDICATOR_AMPLITUDE','INDICATOR_AMPLITUDE = 0.6f')],
        effect='用同一圆环振幅零额外图标区分状态：排队态振幅 0（静止细环）、下载态振幅 0.6f（7 dp 波长波动），并支持确定进度与完成勾/重试四态切换。',
        trigger='点击指示器在未下载→排队→下载中（波动）→已完成→错误间循环，或调节进度滑杆。',
        start={'state':'idle'},end={'state':'queue / downloading / done / error'},
        timing={'duration_ms':None,'easing':None},
        properties={'indicator_size_dp':26,'wavelength_dp':7,'amplitude':0.6},
        mechanism='基于 Material3 Expressive CircularWavyProgressIndicator；振幅 0 与 0.6f 让用户在高速滚动列表中瞬间辨别活跃传输与排队项。',
        interrupt='状态切换即时生效，确定进度平滑追踪目标值。',
        accessibility='提供明确状态文本与可点击切换；减动模式下保持平整圆弧无波动。',
        performance='列表行内轻量 26 dp 路径，避免过密行同时高速重绘。',
        use='列表行离线下载队列、批处理任务状态徽章。',avoid='无文字辅助说明且必须区分精细字节速率的场景。')
    add(p,'nav-avd-morph','导航矢量变形与三圆点波浪','icon-morph',
        [('app/src/main/res/drawable/animated_caret_flip.xml','duration','android:duration="300"'),
         ('app/src/main/res/drawable/animated_more_enter.xml','duration','android:duration="83"')],
        effect='聚合三枚经典矢量动画：两段圆头胶囊反向旋转 ±45° 的 300 ms 折叠箭头、67 ms 阶梯错峰蓄力跳动的三圆点以及 300/600 ms 双轨过冲旋转导航图标。',
        trigger='点击任一图标或一键重播全部三轨矢量动画。',
        start={'active':False},end={'active':True},
        timing={'duration_ms':{'caret':300,'dot_hop':83},'delay_ms':{'dot_stagger':67}},
        properties={'caret_angle_deg':45},
        mechanism='将复杂 path morph 替换为双段旋转、帧对齐路径位移与旋转过冲双轨解耦，兼顾零卡顿与鲜明节奏感。',
        interrupt='重复触发反向收拢或从首帧重启，不堆积冗余节点。',
        accessibility='图标作为装饰配清晰按钮语义标签，减动模式下直达目标姿态。',
        performance='纯矢量变换，清晰度随 DPR 无损缩放。',
        use='底部导航栏激活态、折叠标题箭头与菜单溢出按钮。',avoid='需要写实插画或复杂位图过渡。')

def desktop(p):
    add(p,'search-reveal','搜索框展开与延后交还入口','layout',
        [(SEARCH,'CollapsibleSearchBar','const CollapsibleSearchBar ='),(SEARCH,'handleClear','const handleClear')],
        effect='按钮隐去，容器横向伸展，输入区同时增宽和显现。收回到按钮大小后图标才淡入。',
        trigger='激活触发器、清除、空值失焦或 Esc',start={'width_px':32,'input_width':'0','input_alpha':0,'trigger_alpha':1},
        end={'width':'100% 或设置变体 min(13.75rem,28cqw)','input_width':'100%','input_alpha':1,'trigger_alpha':0},
        timing={'duration_ms':{'width':300,'input':300,'button':100},'delay_ms':{'button_return':300},'easing':'Motion easeInOut，控制点未在组件中配置'},
        properties={'default_size_px':32,'default_icon_px':14,'animated_false_ms':0},
        sequence=['0–100 ms 入口消隐','0–300 ms 容器和输入区伸展','关闭后第 300–400 ms 图标回归'],
        mechanism='外框和输入区各自插值宽度，内层百分比相对正在变化的父宽。状态切换即转焦点，无需等图标淡入。分析上，延迟可避免两个搜索图标重叠。迁移时固定收起锚点，显式区分占位宽度与透明度。',
        interrupt='非空 Esc 仅清空，再次 Esc 才收起并回焦。清除按钮一次清空并收起。空值失焦自动收起，不强夺焦点。受控模式由父级回传新值。',
        accessibility='aria-hidden 按可见性切换。animated=false 时延迟与时长都归零。',
        performance='两层 width 会引发布局，工具栏中检查兄弟节点挤压。避免把搜索请求绑定到宽度帧。',
        use='设置页、有限宽度的列表工具栏。',avoid='一直依赖多条件搜索的工作区。')
    add(p,'browser-cursor-spring','8 弹簧解析弧线 AI 指针','physics',
        [('src/renderer/components/BrowserCursorAnimation.ts','Spring','response = 0.13')],
        effect='由 x/y/heading/stretch/scoot/rotation/visibility/progress 八枚解析阻尼弹簧驱动智能指针，沿三次弧线飞行并随速度拉伸朝向，抵达后模拟点击压弹。',
        trigger='点击画板内任意目标点或按钮自动巡航，观察速度拉伸、转角惯性与抵达脉动。',
        start={'x':80,'y':120},end={'x':'target','y':'target'},
        timing={'duration_ms':None,'spring':{'response_s':0.13,'damping_fraction':0.85}},
        properties={'spring_count':8},
        mechanism='每帧采用闭式欠阻尼解析公式步进 8 组状态量，避免掉帧发散；长距离飞行自动抬高弧线曲率并按切线旋转指针朝向。',
        interrupt='飞行中途点击新目标直接携带现有速度无缝转向。',
        accessibility='提供按钮触发巡航站点，减动模式下直接定位并显示抵达环。',
        performance='纯 Canvas/DOM 轻量变换，无布局抖动。',
        use='AI 浏览器代理自动化演示、教学引导光标与协同指针。',avoid='替代真实用户原生鼠标光标。')
    add(p,'painting-skeleton-reveal','马赛克色块骨架溶解显现','image-reveal',
        [('src/renderer/pages/paintings/components/PaintingSkeletonSurface.tsx','MAX_GRID_CELLS','MAX_GRID_CELLS = 256')],
        effect='生图占位闪烁最多 256 格圆角骨架块；真实图片就绪后各格瞬时采样对应区域均色，闭合缝隙并在 600 ms 内随机错峰溶解显现完整实拍图。',
        trigger='点击“开始生图→显现”观察闪烁占位、色块取样与溶解揭幕，可随时重播。',
        start={'phase':'blinking-skeleton'},end={'phase':'revealed-photo'},
        timing={'duration_ms':{'blink':2000,'fade':600}},
        properties={'max_grid_cells':256},
        mechanism='基于图像离屏缩略像素计算每格平均 RGB 颜色，再用哈希噪声为最多 256 个方块分配不同淡出延迟，形成宛如马赛克融化般的丝滑揭示。演示使用本地实拍山景图。',
        interrupt='重播或换图立即重置相位并重新采样当前图片。',
        accessibility='状态变更播报阶段文本；减动模式下跳过闪烁直接显现清晰图片。',
        performance='离屏采样仅执行一次，单 Canvas 绘制零节点爆炸。',
        use='AI 绘图结果显现、高清图库渐进揭幕。',avoid='极小缩略图或无实图色值的纯文字列表。')

def deck(p):
    add(p,'step-out','胶囊按钮延展为阶梯菜单','container-transform',
        [(UI+'StepOut.kt','StepOutPanel','fun StepOutPanel('),(UI+'StepOut.kt','stepPath','fun stepPath('),
         (UI+'StepOut.kt','stepItem','fun Modifier.stepItem'),(UI+'FrontEndScreen.kt','Motion.Ease','val Ease = CubicBezierEasing')],
        effect='保留按钮顶边，侧边和底边拉出一块带内凹圆角的面板，选项逐行上移浮现。',
        trigger='open 改变，且已测得锚点与内容',start={'edge':'按钮侧边','bottom':'按钮底部','pieces':0},
        end={'edge':'容纳目标宽度','bottom':'按钮底部 + 6dp + 内容高度（向下时）','pieces':1},
        timing={'spring':{'damping_ratio':.8,'stiffness':380,'mass':None},'easing':{'tween':[.2,.8,.2,1]},
          'duration_ms':{'dim':260,'tint':200,'item':220,'item_out':90,'dim_out':300,'edge_out':240,'with_page':160,'tint_out':200},
          'delay_ms':{'first':260,'step':55,'retract':60,'untint':200}},
        properties={'pull_dp':6,'box_corner_dp':16,'fillet_dp':10,'stroke_dp':1.4,'item_y_dp':6,'scrim_argb':'59000000'},
        sequence=['并发推动两条边，遮罩与填充采用 tween','第 i 项等 260+55i ms 后从 6dp 到 0，alpha 从 0 到 1','普通退出先撤项目，60 ms 后收边与退遮罩，200 ms 后恢复颜色','随页面退出只做 160 ms 整体消隐'],
        mechanism='根据宿主剩余空间选择左右侧，必要时向上绘制。路径由锚点与两条运动边构成，扩展宽度很小时限制凹角，避免反折。分析上，展开用弹性定位，关闭用定长曲线交还原位。可用单条 SVG 路径加分层列表移植，避免拼接两个独立圆角矩形。',
        interrupt='LaunchedEffect 的键含 open、测量结果和位置。未长出就关闭可直接回调，进行中翻边先校正侧边。键盘模式退出尝试归还入口焦点。',
        accessibility='项目关闭动画或系统比例为 0 时 Motion.tw/sp 使用 snap，显式延时由 Motion.ms 缩放。键盘模式会重试首项聚焦。',
        performance='Canvas 路径和描边逐帧更新，内容测量是额外成本。复用路径并限制每行独立动画对象数量，跟页面离开时直接整体淡出。',
        use='贴合手柄焦点的少量操作。',avoid='没有稳定锚点的全屏表单。')
    add(p,'frost-freeze-thaw','34 枚分形冰晶与 46 片碎冰崩落','canvas-effects',
        [('app/src/main/java/com/droiddeck/launcher/ui/SessionFrost.kt','CRYSTALS','CRYSTALS = 34')],
        effect='冻结会话时卡片缩至 0.82× 并沿四边凝结生长出 34 枚分形雪花冰晶，同时叠加冷色滤镜矩阵；解冻时冰层碎裂为 46 片受重力与旋转驱动的三角冰渣崩落。',
        trigger='点击冻结/解冻按钮随时打断并切换冰晶凝结与碎冰崩落。',
        start={'frost':0,'scale':1.0},end={'frost':1,'scale':0.82},
        timing={'duration_ms':None,'easing':None},
        properties={'crystals':34,'shards':46,'card_scale':0.82},
        mechanism='为卡片尺寸预生成分形针状晶体与三角碎片表；冻结期按晶体延迟逐笔绘制生长，解冻期为碎片赋予外爆初速度、重力加速度与旋转角速度。背景使用本地实景插画。',
        interrupt='冰封或崩落途中反向点击直接重算下一阶段，无资源泄漏。',
        accessibility='提供明确语义按钮状态与文字提示；减动模式下仅切换静态冷色调与文字徽章。',
        performance='预生成晶体表避免每帧分配对象，单 Canvas 高效绘制。',
        use='挂起/冻结应用会话、休眠状态反馈与创意游戏 UI。',avoid='高频刷新的金融图表或严重强调低能耗的常驻微件。')
    add(p,'empty-library-coin-ripple','斜向封面墙波纹与 3D 弹跳硬币','canvas-effects',
        [('app/src/main/java/com/droiddeck/launcher/ui/EmptyLibrary.kt','RIPPLE_MS','RIPPLE_MS = 1250f')],
        effect='-13° 斜向无尽漂移封面墙上，一枚金属硬币飞入砸击屏幕产生 1250 ms 径向涟漪波纹；之后任意点击墙面均可再次激起水波与 3D 翻转硬币。',
        trigger='点击画布任意位置触发水波冲击波与硬币翻滚弹跳，或点重播完整入场。',
        start={'phase':'idle-drift'},end={'phase':'ripple-and-coin-bounce'},
        timing={'duration_ms':{'ripple':1250,'impact':2200,'drift':75000}},
        properties={'tilt_deg':-13},
        mechanism='结合斜向矩阵漂移封面、基于半径距离差的正弦波衰减环与硬币投影压扁缩放，赋予空状态极强互动生命力。封面使用本地实景图。',
        interrupt='多次点击可并发叠加最多 4 道涟漪环而不卡顿。',
        accessibility='提供按钮触发交互与空状态文字说明，减动模式下静止呈现。',
        performance='单 Canvas 绘制且限制并发波纹数，保证 60 FPS 流畅度。',
        use='游戏库/画廊空状态彩蛋、欢迎页背景与品牌展示。',avoid='强干扰正文阅读的后台长驻高饱和滚动墙。')
    add(p,'drop-sheet','顶部幕帘面板与解耦弹性按钮','gesture-sheet',
        [('app/src/main/java/com/droiddeck/launcher/ui/DropSheet.kt','DROP_PIECES','DROP_PIECES = 12')],
        effect='从屏幕顶部拉下带 12 个错峰内容项的快捷控制幕帘，底部手柄按钮通过独立 ride 弹簧与幕帘脱钩微微上弹跟随。',
        trigger='点击拉下/收起按钮或直接上下拖拽手柄测试过门槛吸附。',
        start={'open':False,'progress':0},end={'open':True,'progress':1},
        timing={'duration_ms':None,'easing':None},
        properties={'pieces':12},
        mechanism='将面板位移 pull、内部内容错峰 pieces(12) 与触发按钮弹跳 ride 拆为独立弹簧变量，使开合瞬间具有鲜明的重量与缓冲层次。',
        interrupt='开合途中反向点击或拖拽即时中断接管。',
        accessibility='收起时内容区 inert 防误聚焦，Esc 快捷收起。',
        performance='纯 transform/opacity 驱动，无反复测量高度。',
        use='掌机/移动端顶部快捷控制栏、下拉工具抽屉。',avoid='长篇复杂多层嵌套表单。')
    add(p,'flight-dot-hop','胶囊坍缩与速度拉伸飞点交接','container-transform',
        [('app/src/main/java/com/droiddeck/launcher/ui/SharedMotion.kt','FlightDot','val t = 3')],
        effect='点击源胶囊后先压扁坍缩为圆点，再沿上方拱起 80 px 的二次贝塞尔抛物线按速度切线方向拉伸飞行，半程回调唤醒目标槽位高亮。',
        trigger='点击任意源标签或播放按钮，观察 150 ms 坍缩 + 300 ms 飞点弧线 + 半程交接点亮。',
        start={'source':'capsule'},end={'target':'rail-slot'},
        timing={'duration_ms':{'collapse':150,'flight':300},'delay_ms':{'half_handoff':150}},
        properties={'arc_lift_px':80},
        mechanism='两阶段插值：v∈[0,1) 令宽高收敛至直径 2r 且叠加正弦挤压；v∈[1,2] 按二次贝塞尔求切线角并将椭圆拉长 (1+0.5·sin(πp))、压扁 (1-0.25·sin(πp))。',
        interrupt='快速连续点击并发管理多枚飞行点互不阻断。',
        accessibility='状态变化即时可达，减动模式下直接跳过飞行激活目标。',
        performance='单层覆层 Canvas 仅绘单椭圆，开销极低。',
        use='跨区收藏加入、导航切换视觉锚点与消息投递反馈。',avoid='无空间方位关系的同位原地切换。')

def lilt(p):
    add(p,'cursor-leap','跨层焦点起跳与落地压缩','spring',
        [('ui/cursor.go','Cursor.Leap','func (c *Cursor) Leap'),('ui/cursor.go','Cursor.draw','func (c *Cursor) draw'),
         ('ui/layers.go','layerStack.close','func (s *layerStack) close'),('ui/layers.go','cursor.Leap','cursor.Leap()'),
         ('anim/value.go','Value.Bump','func (v *Value) Bump'),('ui/theme.go','CursorLeap','CursorLeap =')],
        effect='焦点框随换层脉冲升起并略微变宽，落地后短暂压扁再回到目标框。',
        trigger='已有顶层时压入非 Toast 层，或成功关闭顶层',start={'lift':0,'press':0},end={'lift':0,'focus':'新层或恢复的焦点'},
        timing={'spring':{'CursorLeap':{'response_s':.63,'damping_ratio':.45,'mass':None}}},
        properties={'bump':3,'grow':2,'kick':'bump × (2π/response) × e','inset':'3 × press − 2 × lift / 3'},
        sequence=['切换触发速度脉冲','四边追踪和 lift 分别更新','叠加按压与 lift 后像素化绘制'],
        mechanism='Bump(3) 施加速度而非把目标抬高 3。自然角频率 ω=2π/0.63。当前 lift 为 h 时，中心上移 h，左右各扩大 2h/3，上下各扩大 h/3。欠阻尼会产生负 h，直接产生落地压缩。迁移时将屏幕坐标焦点框与层内滚动分开计算。',
        interrupt='后续 Kick 叠加到现有速度，根页关闭被拒不会触发起跳。失焦收至中心，clear 会重置所有位移。',
        accessibility='可反色时绘制反色圆角，否则退回描边。未确认全局减动开关，移植建议禁用脉冲但保持焦点可见。',
        performance='单标量叠加到四边后像素对齐，无需给每行加弹簧。检查小尺寸下收缩到不足一个像素的消失条件。',
        use='遥控器或掌机在同一焦点位置跨层交接。',avoid='连续滚动每一行都跳起，或把响应参数当固定时长。')


# Each note describes one bounded check, remaining gap or observable difference.
NOTES_BY_CODE = {
'1611':'磁吸按半档半径的 smoothstep 重写。基线跨档即提交，新版 seek 只通知档位，finish 在成功释放后提交。演示可切换提交策略。',
'1612':'保留 2400 ms 周期与时间步上限。重建方向、三段光场、条纹与闪点，噪声和色域由 Canvas 近似。',
'1613':'补充双指及平移边界。基线 withTiming 未声明时长。新版 useImageZoom 拆出 240 ms timing 和 300 ms 回弹，示例按基线交互。',
'1614':'核对展开与收回使用不同缓动，面板定位及系统触觉仍由宿主决定。',
'1615':'底部吸附的真实结算时长由依赖决定。浏览器不能覆盖原生嵌套滚动争用。',
'1616':'由临界阻尼近似改为 k=248、c=31.5、m=1 的双实根解。600 ms 只限定采样窗口。',
'2611':'新版窄屏改用 Material3 ModalBottomSheet 且跳过半展开，350 ms 仍见于宽屏淡入。旧版锚点模型仅适用基线。',
'2612':'进入和移出须按交互类型区分，网页阴影近似平台 elevation。',
'2613':'旋转周期有显式定义。进度补间与 Crossfade 仍委托依赖。',
'2614':'补入 100 ms 采样窗口，位置继续跟手，平台淡出时长无固定值。',
'2615':'补充左侧和右侧章节条，滑移 200 ms 与淡入淡出 150 ms 并行。系统栏单独验证。',
'2616':'旧 Navigator.kt 路径在新快照消失。保留旧版共享轴示意，预测手势另见 2617，两者不互推默认时长。',
'3611':'对照动画与清理的不同时间点，独立页仅刻画归位轨道。',
'3612':'核对遮罩先结束而内容继续入场。原生 HTML dialog 的焦点机制与 React 组件分开。',
'3613':'确认关键帧时间，未给全部色块补造错峰。格数与数据为样本。',
'3614':'拖动即时更新，程序化宽度改变才使用动画。浏览器未包含完整应用布局。',
'3615':'外层透明度与内层缩放分离，补齐四侧各半 rem 入场。定位避让与挂载池未模拟。',
'3616':'保留逐帧目标与 50 帧时钟，不能推算为固定时长。',
'3617':'仅对文字施加裁切渐变，保留线性循环。字体与颜色由示例环境提供。',
'4611':'按下缩小与阴影分轨。手柄按键映射与真机触觉待验证。',
'4612':'检查双边追赶和尾缘延迟。示例仅覆盖横向标签，不含跨行转向。',
'4613':'核对快速切换期间独立的两边延迟，浏览器焦点不能验证 Compose 焦点组。',
'4614':'改用 HSV 饱和度 0.9、亮度 1 的原始色相对。未叠加主题最终可读性修正。',
'4615':'延迟先截断再按动效比例取整，补齐中心缩放、正弦圆角、渐变合并和单次覆盖信号。',
'4616':'上拉和错峰分开核对。新版 LiftSheet 还修改了漂移时钟，当前示例未模拟图片纹理。',
'4617':'保持分段相位，图形为独立弧线，不能替代品牌轮廓。',
'4618':'新版目标分支内容淡入由 240 降至 220 ms，图块延迟由 140 降至 120 ms，淡出由 220 降至 200 ms。示例保留基线普通分支。',
'4619':'Android 会话切换仅做容器内位移对照，未执行跨进程窗口交接。',
'5611':'内块按 48% 宽、2% 与 50% 两个端点插值，文字换色统一为 500 ms。',
'5612':'主轨从示例 360 ms 校至 500 ms，恢复上游贝塞尔曲线与 100 ms 文字轨。',
'5613':'标题 300 ms 退场，圆点和间隙 500 ms 合拢。保留即时命中切换，防止快速重开误击。',
'6611':'忙碌延迟与结果保持分开。网络响应时间为模拟输入。',
'6612':'填充进度使用 ChipSpring，Response 不作为结束时间。',
'6613':'保留前后缘各自时间常数。跨层附加位移见 6624。',
'6614':'按下与回弹分开。压缩量叠加于焦点边框，不能当按钮整体缩放。',
'6615':'检查弹出与返回目标位置，浏览器无法验证原生合成层。',
'6616':'跟手阶段与释放后的回弹分开。触摸惯性需在设备复核。',
'6617':'检查抽屉侧向进退。叠层焦点与上层消失边界仍需设备测试。',
'6618':'按住确认与提前释放分别验证，700 ms 为示例传入的阈值。',
'6619':'勾选与填充共享进度，图标栅格化仅在浏览器观察。',
'6620':'起始等待和终端驻留分开，文本宽度由本地字体决定。',
'6621':'核对页面宽度三分之一的视差，跨层焦点冲量另见 6624。',
'6622':'各行响应随距离变化。父子滚动值与设备像素取整仍需原生对比。',
'6623':'停留时间与进出弹簧分开，超长文本换行待验证。',
'7611':'保留三段不同时长与过冲曲线（悬停 250 ms、按压 34 ms、复位 600 ms），将原片段顶层裸标签样式隔离在组件命名空间内。',
'7612':'保留 200 ms cubic-bezier(0.27,0.2,0.25,1.51) 滑块过冲与拖尾短线，将原 display:none 改为视觉隐藏以保留键盘聚焦。',
'7613':'保留 50 ms×index 字母阶梯延迟与中心双线 200 ms 展开，固定本地输入交互，无外部依赖。',
'7614':'保留 1000 px 透视与 800 ms Y 轴 180° 翻转，补齐点击/键盘翻转、背面 inert 隔离与减动静态切换。',
'7615':'保留 400 ms 勾选 / 200 ms 取消非对称 SVG 描边与 1500 ms 外圈波纹（scale 20），补齐 :focus-visible 与紧凑波纹开关。',
'7616':'保留 300 ms cubic-bezier(0.68,-0.55,0.27,1.55) 回拉过冲弹出，改用原生按钮 + 纯 transform/opacity 并补 Esc 关闭。',
'7617':'保留 2.4 s 双色块对角追逐周期与 cubic-bezier(0,0,0.24,1.21) 过冲，补齐暂停与 reduced-motion 静态显示。',
'8611':'保留 640/460 ms 圆形 clip-path 墨滴蔓延、3 粒扇形墨珠与 520 ms 滑块弹跳，剥离原站画廊外框与 Geist 字体。',
'8612':'复现 ±135° / 27° 步进（10 档）、0.32 档位柔度、22° 橡皮筋与 exp(-15t)cos/sin(13t)（0.48 s）解析弹簧，补键盘操作。',
'8613':'复现 1100 ms 蓄力、240 ms 短按提示、55% 起 ±0.6 px 微颤、解析弹簧回退与 168→50 px 收缩描勾，移除自动循环复位。',
'8614':'复现 11 格循环滚轮、420 ms 过冲滚动、420 ms 长按起跳 + 140→45 ms 加速与 300 ms 触边轻晃。',
'8615':'复现定向拉伸（0.6× 正交压窄、上限 0.18）、18 px 二维橡皮筋与 exp(-15t)cos/sin(13t) 二维解析弹簧。',
'8616':'复现 12 px 平方根磁吸、88% 位移或 >32% 且 >450 px/s 速度双门槛与 0.4× 速度弹簧回弹。',
'8617':'复现 520/240 ms 心形弹跳、冲击环、延迟 60 ms 的 8 粒奇偶半径火花（560 ms）与 380 ms 无重叠滚数。',
'8618':'复现 2.4 s 三页负相位 3D 折纸循环（86 px、perspective 1.7×、-30 ms/-0.065/-0.13 延迟），补暂停与减动降级。',
'9311':'复现桌面右下角 333 ms 滑入、167 ms 滑出、250 ms 队列重排与右滑超 1/3 宽度关闭；Qt 亚克力/不抢焦属性仅在 Web 近似。',
'9312':'复现 16 ms 定时器与 FILL_EASING=0.25 指数趋近补间及相邻分块自动融合，不含真实多线程网络下载。',
'9313':'复现 2000 ms 双相伸缩旋转弧（450*t / 180*t 与 450+630*(t-1) / 180*(2-t)）及 16 px 环与 6 px 停止块几何。',
'9314':'复现 200 ms OutCubic 折叠展开与目录联动；委托给外部 qfluentwidgets 的箭头旋转参数继续保持 null。',
'9315':'复现 150 ms OutCubic 左至右 1 px 下划线（基线 +2 px），编辑态隐藏归零；独立 Web 演示近似 Qt QVariantAnimation。',
'9316':'复现 16 ms / 0.25 指数趋近底边 3 px 进度线与三态语义色；外部 InfoBar 自身显隐时长保持 null。',
'9811':'复现 235 ms 15 帧实测 Hermite 压弹（最低 0.667、超调 1.052）与 500 ms 四象限旋转方片及 180 ms 松手底光淡出。',
'9812':'复现 200 ms 键缝最短路脉冲、260 ms 回车全盘横扫与 5 级硬边拖尾，不含 Android 物理多点触控采集。',
'9813':'复现 0.8/800 胶囊弹簧展开、0.7/1000 高亮圆盘弹簧追踪与 60 ms 滞留 + 90 ms 淡出，不含原生 Overlay Window。',
'9814':'复现分体键盘 0.64/480 弹簧合拢、8% 吸合门槛与合拢后 12% 轻压回弹；未显式配置 duration_ms 保持 null。',
'9815':'复现 1000 ms 锁边 / 500 ms 解锁对称双弧扫掠与 360 ms 三周期正弦阻尼拒拖横抖，Web 容器替代 WindowManager 坐标。',
'9816':'复现 0.62/520 双锁浮出、0.55/700 1.12× 磁吸、110/380 ms 闪环与 1000 ms FastOutLinearIn 底栏蓄力 + 0.45 鼓弹。',
'9817':'复现 0.5× 尽头橡皮筋阻尼、150 ms 回弹与 240 ms 强调减速揭幕 / 180 ms 收起即时放行触摸，不含真实 Rime 引擎。',
'9911':'复现 650 ms 四通道二阶阻尼滚轮（位置 0.55/0.353 s）、150 ms 空间波浪与 420 ms 四次缓出计数模式，独立 Web 重写。',
'9912':'复现四态解析弹簧（open 0.45/0.62、close 0.42/1、peek 0.32/0.68）、10 px 焦散渐显与 7 日柱错峰；动态时长保持 null，不含 AppKit 遮罩。',
'9913':'复现 0.5 s / 0.86 跨窗定位弹簧（上限 650 ms）、160 ms 幽灵交叉淡入与 160 ms 悬浮胶囊变形，单页近似三窗体宿主。',
'9914':'复现 280 ms WAAPI FLIP 换位、240 ms 入场 18 ms 错峰（7 px 上浮）与 420 ms 占比条同步缩放，不含 40 行超大规模数据。',
'9915':'复现 2900 ms 拓扑波导周期、TRAVEL_END=0.22 / BEAM_END=0.25、偏态钟形波峰与 4 层无 shadowBlur 同轴描边。',
'9916':'复现单调保形三次贝塞尔（inset 0.14）500 ms 路径插值、480 ms 终点脉冲与 620 ms 闪电柔光；WAAPI 未显式传 easing 保持 null。',
'9917':'复现 240 ms 悬停起动、100 px/s 恒速左移、尾端自动撤除 24 px 渐隐遮罩与减动下手动横滑降级。'}

def enrich(projects):
    for pid,p in projects.items():
        index=REVIEW/(pid+'.json')
        initial=p.get('initial_review')
        if index.exists():
            info=json.loads(index.read_text(encoding='utf8'))
        elif initial:
            info=dict(initial,base=p['commit'],repo=p['repo'].split('github.com/')[-1],
                      snapshot=None,total_blobs=initial['verified_blobs'])
        else:
            # Checked-in per-project review metadata suffices to locate restored read-only trees.
            saved=json.loads((ROOT/'projects'/pid/'references/motion-review.json').read_text(encoding='utf8'))['version']
            info=dict(saved,base=saved['baseline'],repo=p['repo'].split('github.com/')[-1],
                      snapshot=saved['source_snapshot'].split('/')[-1] if saved['source_snapshot'] else None,
                      total_blobs=saved['verified_blobs'])
        assert info['base']==p['commit'] and p['repo'].removesuffix('.git').lower().endswith(info['repo'].lower())
        snapshot=info.get('snapshot')
        root=REVIEW/snapshot if snapshot else p['root']
        license_file=p.get('license_file','LICENSE')
        assert text_file(root,license_file)==text_file(p['root'],license_file)
        review_date=p.get('analysis_date',DATE) if initial else DATE
        version=dict(date=review_date,branch=info['branch'],commit=info['commit'],commit_date=info['commit_date'],
                     baseline=p['commit'],source_snapshot=root.relative_to(WORK).as_posix() if snapshot else None,
                     verified_blobs=info.get('verified_blobs'),archive_sha256=info.get('archive_sha256'))
        if snapshot:
            if pid in (PHONE,DESK):
                path='package.json'
                number=json.loads(text_file(root,path))['version']
            else:
                path='app/build.gradle'+('.kts' if pid==M else '')
                number=re.search(r'versionName\s*=?\s*"([\d.]+)"',text_file(root,path))[1]
            version.update(package_version=number,version_url=p['repo']+'/blob/'+info['commit']+'/'+path)
        p.setdefault('metadata',{})['motion_review']=version
        before=len(p['animations'])
        if pid in [M,PHONE,DESK,D]:
            assert info['verified_blobs']==info['total_blobs']
            q=dict(p,root=root,commit=info['commit'])
            q.setdefault('license','Apache-2.0' if pid==M else 'AGPL-3.0')
            {PHONE:phone,M:mihon,DESK:desktop,D:deck}[pid](q)
        elif pid=='lilt':
            lilt(p)
        rows=[]
        for i,(slug,spec,_) in enumerate(p['animations']):
            code=CODES[spec['id']]
            new=i>=before
            detail=[]
            for ref in spec['sources']:
                path=ref['path']
                if any(r['path']==path for r in detail):continue
                file=root/path
                sha=hashlib.sha256(file.read_bytes()).hexdigest() if file.exists() else None
                state=('supplement' if new else 'moved-or-removed' if sha is None else 'unchanged' if sha==ref['sha256'] else 'changed')
                detail.append(dict(path=path,source_sha256=ref['sha256'],review_sha256=sha,status=state,
                    reviewed_url=p['repo']+'/blob/'+info['commit']+'/'+path if sha else None))
            entry=dict(code=code,id=spec['id'],source_commit=spec['sources'][0]['commit'],added=new,files=detail,
                review=NOTES_BY_CODE.get(code, spec['effect']) if not new else spec['effect'])
            rows.append(entry)
        rows.sort(key=lambda r:r['code'])
        folder='projects/'+pid+'/references/motion-review'
        method=('新快照按 Git 树校验 '+str(info['verified_blobs'])+' 个文件，复核所引文件的 SHA-256，根许可文本与基线一致。'
                if snapshot else info['notes'] if initial and info.get('notes') else 'GitHub 比较显示 dev 仅有 README 变化，代码哈希沿用 main。' if pid=='lilt' else '复核提交与基线一致，直接核对原快照。')
        # Supplemental discovery is limited to changed source files and never labels a hit as a verified animation.
        hits=[]
        if snapshot:
            inventory=json.loads((ROOT/('projects/'+pid+'/references/file-inventory.json')).read_text(encoding='utf8'))
            old={e['path']:e['sha256'] for e in inventory['files']}
            for file in root.rglob('*'):
                if file.suffix not in {'.kt','.ts','.tsx','.css','.xml','.js','.scss'}:continue
                path=file.relative_to(root).as_posix()
                if re.search(r'test|mock|doc/|fixture|assets|strings|stories',path,re.I):continue
                b=file.read_bytes()
                if hashlib.sha256(b).hexdigest()==old.get(path):continue
                n=len(re.findall(r'animate|keyframes|spring\(|withTiming|transition:|Animated|\.motion|Motion\.|tween\(|requestAnimationFrame|\.snapTo\(',b.decode('utf8',errors='ignore')))
                if n:hits.append(dict(path=path,hits=n))
        hits.sort(key=lambda r:(-r['hits'],r['path']))
        dump(folder+'.json',dict(project=pid,version=version,method=method,animations=rows,candidates=hits))
        if snapshot:
            method+=f" [版本 {number}]({version['version_url']})。"
        lines=[f'# {pid} 动画复核 · {review_date}', '',
            f"基线 [`{p['commit'][:12]}`]({p['repo']}/tree/{p['commit']}) · 复核 {info['branch']} [`{info['commit'][:12]}`]({p['repo']}/tree/{info['commit']})。{method}",
            '', '每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。','',
            f'[逐文件哈希和复核链接](motion-review.json) · [全部预览](../../../previews/{pid}/README.md)。新增快照在排除测试、资源等路径后有 {len(hits)} 个新增或有变化的文本候选文件命中动效词，命中量不代表动画数量。' if snapshot else '[逐文件哈希与复核链接](motion-review.json)','',
            '| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |','|---|---|---|---|']
        by_id={s['id']:s for _,s,_ in p['animations']}
        for row in rows:
            spec=by_id[row['id']]
            status='新增' if row['added'] else '路径变动' if any(f['status']=='moved-or-removed' for f in row['files']) else '有变化' if any(f['status']=='changed' for f in row['files']) else '相同'
            lines.append(f"| [{spec['name']}（{row['code']}）](../animations/{row['id'].split('.')[-1]}/README.md) | `{row['source_commit'][:12]}` | {status} | {row['review']} |")
        if pid==PHONE:
            lines.extend(['','### 补充源码','',
                f"- [新版图片缩放的定时与释放](https://github.com/CherryHQ/cherry-studio-app/blob/{info['commit']}/src/frontend/hooks/useImageZoom.ts#L15-L20)",
                f"- [新版滑杆 seek 与 finish](https://github.com/CherryHQ/cherry-studio-app/blob/{info['commit']}/src/frontend/features/chat/components/ChatInput/effortSlider/hooks/useEffortSliderGesture.ts#L96-L145)"])
        write(folder+'.md','\n'.join(lines))
