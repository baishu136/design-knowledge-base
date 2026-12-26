"""Expansion batch of high-value, complex, creative animations pinned to base commits."""
from build import source, animation


def _add(p, slug, name, category, locators, **kwargs):
    refs = [source(p, path, sym, needle) for path, sym, needle in locators]
    animation(p, slug, name, category, refs, **kwargs)


def expand_base_projects(projects):
    # 1. Uiverse Galaxy (+2 MIT standalone CSS/SVG masterpieces)
    ug = projects['uiverse-galaxy']
    _add(
        ug, 'crystal-pyramid-3d', '虹彩 3D 水晶四棱锥', 'loading',
        [('loaders/andrew-demchenk0_orange-monkey-2.html', 'pyramid-loader', 'animation: spin 4s')],
        effect='4 片 clip-path 等腰三角面以 rotateX/Z 折出中空四棱锥，4 s 连续 Y 轴自旋并投射底部柔光模糊阴影。',
        trigger='挂载即循环播放；可暂停或调速观察各面折角与虹彩渐变。',
        start={'rotateY_deg': 0},
        end={'rotateY_deg': 360},
        timing={'duration_ms': 4000, 'easing': {'name': 'linear'}, 'repeat': 'infinite'},
        properties={'tilt_x_deg': -20, 'side_angle_deg': 30, 'faces': 4},
        mechanism='容器开启 transform-style: preserve-3d 并倾斜 rotateX(-20deg)，4 个三角 clip-path 面片以 center top 为原点分别绕 Z/X 轴旋转 ±30°，辅以 conic-gradient 与底部 translateZ(-40px) blur(12px) 阴影。',
        interrupt='CSS animation-play-state 可瞬时冻结/恢复；减动模式下保持静止晶体姿态。',
        accessibility='独立示例补充 role="status"、暂停按钮与 prefers-reduced-motion 静止回退。',
        performance='纯合成层 transform 自旋，阴影层仅单次模糊；避免在长列表内高密度堆叠。',
        use='AI 推理等待、创意加载页或轻量三维装饰视觉。',
        avoid='需要精确进度百分比或低端机上同时展示数十个实例。',
    )
    _add(
        ug, 'gooey-liquid-ring', 'Gooey 液态融球加载环', 'loading',
        [('loaders/fanishah_wicked-wasp-20.html', 'filter#gegga', 'stdDeviation="7"')],
        effect='同心双差速圆弧（10 s / 3 s）挂载真实 SVG 高斯模糊 + 透明阈值矩阵滤镜，产生液态拉丝与融断环动效。',
        trigger='挂载即循环；支持暂停与调整液态粘滞阈值观察融球连接程度。',
        start={'stroke_dashoffset_px': 0},
        end={'stroke_dashoffset_px': -403},
        timing={'duration_ms': {'outer': 10000, 'inner': 3000}, 'easing': {'name': 'linear'}, 'repeat': 'infinite'},
        properties={'blur_std_dev': 7, 'radius_px': 64, 'dashoffset_end_px': -403, 'stroke_width_px': 23},
        mechanism='半径 64 的圆周长约为 402.12 px，偏移至 -403 px 实现无缝闭环；feGaussianBlur(7) 后经 feColorMatrix alpha×20 - 10 二值化重塑边缘，并叠加偏移模糊阴影层。',
        interrupt='CSS 播放控制与滤镜解耦，暂停时瞬时保留当前液态桥接形态。',
        accessibility='独立示例补充 aria-label 与减动静止帧。',
        performance='SVG feGaussianBlur 会触发离屏光栅化；建议限定单实例小画幅使用。',
        use='品牌等待页、液体状态可视化与创意 Spinner。',
        avoid='全屏超大尺寸或极弱 GPU 环境下无限并发。',
    )

    # 2. UI Moments (+5 MIT tactile & physics originals)
    um = projects['ui-moments']
    _add(
        um, 'tide-progress', 'Tide Progress 潮汐液面进度', 'progress',
        [('gallery/originals/index.html', '#tide-progress', 'id="tide-progress"')],
        effect='液面随进度升降并伴随物理晃动波浪，进度文字通过双色裁剪在液面内外实时反相显示。',
        trigger='拖动进度滑杆、点击预设档位或触发注水脉冲。',
        start={'progress': 0.55},
        end={'progress': 'target [0, 1]'},
        timing={'duration_ms': None, 'easing': None},
        properties={'wave_mode': 'dual-sine slosh', 'text_inversion': 'clipped dual-layer'},
        mechanism='使用实时正弦叠加波浪与阻尼晃动角速度，当目标进度突变时注入额外波幅并在液面上下绘制两层同位反相百分比文字实现高对比穿透效果。',
        interrupt='连续调节进度直接累加能量并平滑收敛，无需中断重建。',
        accessibility='原生 range/按钮同步 aria-valuenow，减动模式下保持平整液面静止。',
        performance='Canvas 单层轻量波形裁剪，60 FPS 压力极低。',
        use='存储用量、电池电量、水波下载进度等具象化仪表。',
        avoid='极小徽章尺寸或严禁动态纹理的金融报表。',
    )
    _add(
        um, 'leaf-tabs', 'Leaf Tabs 3D 翻页选项卡', 'navigation',
        [('gallery/originals/index.html', '#leaf-tabs', 'id="leaf-tabs"')],
        effect='切换 D/W/M 周期时指示叶片在 3D 透视下抬升 translateZ(14px) 并绕 Y 轴翻转，联动柱状数据错峰重排。',
        trigger='点击或按左右方向键切换 Tab。',
        start={'rotateY_deg': 0, 'translateZ_px': 0},
        end={'rotateY_deg': 180, 'translateZ_px': 14},
        timing={'duration_ms': None, 'easing': None},
        properties={'lift_z_px': 14, 'flip_deg': 180},
        mechanism='指示页签与各柱条独立绑定 3D 旋转与高度缩放轨道，保持文字始终可读同时突出切换空间层次。',
        interrupt='快速连续切换直接重定向到目标槽位与新数据集。',
        accessibility='完整 role="tablist"/role="tab" 与方向键导航，减动下瞬时切换高度与高亮。',
        performance='纯合成层 transform，重排成本为零。',
        use='周/月/年统计切换、分段视图卡片。',
        avoid='选项过多（超过 5 项）或垂直堆叠窄列表。',
    )
    _add(
        um, 'pull-cord', 'Pull Cord 阻尼拉绳开关', 'gesture',
        [('gallery/originals/color.html', '#pull-cord', 'id="pull-cord"')],
        effect='向下拖拽或点击灯绳触发物理开关灯，松手后绳结沿阻尼弹簧纵向回弹并伴随微摆。',
        trigger='向下拖拽越过阈值、快速轻拉或按空格切换。',
        start={'pull_px': 0, 'lit': False},
        end={'pull_px': 0, 'lit': True},
        timing={'duration_ms': None, 'easing': None},
        properties={'physics': 'damped vertical spring', 'threshold_trigger': True},
        mechanism='SVG 路径实时连接灯座与可拖拽坠饰，超过触发距离即刻翻转明暗状态并切换辉光，松手携速度交还二阶阻尼弹簧复位。',
        interrupt='回弹途中再次抓住立即接管位置与速度。',
        accessibility='支持按钮回车/空格直切与 aria-pressed 状态播报。',
        performance='单条 SVG 直线与轻量径向光源，零布局抖动。',
        use='深浅主题彩蛋开关、阅读灯控制与拟物微交互。',
        avoid='高频批量操作表单或无障碍纯文本工具栏。',
    )
    _add(
        um, 'merge-drops', 'Merge Drops 磁吸融球液滴', 'gesture',
        [('gallery/originals/visual.html', '#merge-drops', 'id="merge-drops"')],
        effect='拖动小液滴靠近主液滴时通过 SVG Gooey 滤镜实时拉丝融合，拉远后橡皮筋拉断并回弹合并。',
        trigger='拖动小液滴或点击演示融合/分离。',
        start={'merged': False},
        end={'merged': True},
        timing={'duration_ms': None, 'easing': None},
        properties={'blur_std_dev': 7, 'alpha_matrix': '22 -9'},
        mechanism='feGaussianBlur(stdDeviation="7") 与 feColorMatrix alpha 斜率 22、偏移 -9 将两枚圆形合成光滑代谢融球，外层叠加二维橡皮筋阻尼与磁吸。',
        interrupt='拖拽随时接管位置；松手根据距离阈值决定吸附合并或弹回待机位。',
        accessibility='提供键盘/按钮切换合并分离态与状态提示。',
        performance='小画幅 SVG 滤镜渲染轻盈，避免放大至整屏。',
        use='上传投放区、拖放组合与趣味微交互演示。',
        avoid='精确对齐网格或大量并发粒子融球。',
    )
    _add(
        um, 'elastic-string', 'Elastic String 弹性拨动琴弦', 'gesture',
        [('gallery/originals/gestures.html', '#elastic-string', 'id="elastic-string"')],
        effect='拨动或点击拉扯 SVG 二次贝塞尔琴弦后，琴弦继承释放速度产生高频欠阻尼往复余震直至平静。',
        trigger='拖拽弦身任一点释放或按空格/按钮拨弦。',
        start={'deflection_px': 0},
        end={'deflection_px': 0},
        timing={'duration_ms': None, 'easing': None},
        properties={'anchor_path': 'M14 60 Q110 60 206 60', 'model': 'underdamped oscillator'},
        mechanism='控制点随指针横纵移动并在松手后按二阶欠阻尼谐振方程衰减归零，真实呈现拉得越偏、余震越久的物理反馈。',
        interrupt='余震中再次按下立即钳制控制点，绝不产生突变跳变。',
        accessibility='支持焦点后空格键拨弦，减动模式下静态展示基准弦。',
        performance='仅更新单条 path d 属性，开销可忽略。',
        use='分隔线微交互、音频调节反馈与玩具感阻尼控件。',
        avoid='干扰文字阅读或常驻重要操作区。',
    )

    # 3. CyIME (+2 base-commit animations)
    cy = projects['cyime']
    _add(
        cy, 'keyboard-background-motion', '自适应帧率键盘背景慢速运镜', 'background',
        [('app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardBackgroundMotion.kt', 'BackgroundMotionPath', 'MAX_SCALE = 1.12f')],
        effect='键盘壁纸在 1.0–1.12× 之间平滑放大、平移或三段轮播；依据最远角点移速自适应调整 50–400 ms 帧间隔以大幅省电。',
        trigger='选择运镜模式（放大/缩小/平移/轮换），观察实时缩放、平移坐标与省电帧间隔 HUD。',
        start={'scale': 1.0, 'shift': 0},
        end={'scale': 1.12, 'shift': 0.06},
        timing={'duration_ms': {'frame_min': 50, 'frame_max': 400, 'return_fade': 800}, 'easing': {'name': 'ease-in-out'}},
        properties={'max_scale': 1.12, 'max_step_px': 0.5, 'frame_interval_min_ms': 50, 'frame_interval_max_ms': 400, 'return_fade_ms': 800},
        mechanism='最大缩放 1.12 倍带来四周 6% 安全平移裕度；仅当最快速角点预计位移超过 0.5 px 才提交下一帧，否则把刷新间隔拉长至最高 400 ms；缩放尽头以 800 ms 淡入回起点避免倒放眩晕。',
        interrupt='收起键盘冻结时间累加，重新弹出无缝续播，绝不跳帧。',
        accessibility='减动模式下锁死静止居中裁切，零后台帧调度。',
        performance='自适应帧率把慢速阶段功耗降至约 1/8；示例使用本地实拍/插画图片零外链。',
        use='移动键盘皮肤、桌面常驻壁纸面板与低功耗慢运镜。',
        avoid='需要高帧率响应的交互游戏或强信息前景无暗化遮罩。',
    )
    _add(
        cy, 'sound-ribbon-spectrum', '32 频段梅尔镜像声带波形', 'visualization',
        [('app/src/main/java/com/kingzcheung/xime/ui/caption/SoundRibbon.kt', 'SoundRibbon', 'ATTACK = 32f')],
        effect='32 段对数梅尔频谱插值为 128 点水平镜像丝带波形，左低频右高频，快攻（32）慢放（7）包络让语音轮廓稳定可读。',
        trigger='点击切换模拟人声/齿音/爆破音或静音待机，观察频带能量衰减与静默零重绘休眠。',
        start={'bands': 'flat floor'},
        end={'bands': '128-point mirrored ribbon'},
        timing={'duration_ms': None, 'easing': None},
        properties={'attack_rate': 32, 'release_rate': 7, 'points': 128, 'floor': 0.06, 'loud': 0.55, 'reach': 0.92},
        mechanism='能量高于 FLOOR=0.06 才经 sqrt 曲线抬升至半高 92%，上升按 exp(-ATTACK*dt) 快速响应、下降按 exp(-RELEASE*dt) 柔和托尾；完全静音自动停表避免空耗。',
        interrupt='新音频帧直接覆盖目标包络，攻放滤波器天然连续不跳变。',
        accessibility='纯装饰性可视化，字幕文本承担全部可访问语义；减动模式下保持基准细线。',
        performance='单条闭环填充路径，低功耗设备轻松保持 30 Hz。',
        use='实时语音字幕条、语音输入 HUD 与无障碍发声反馈。',
        avoid='需精确 dB 读数的专业音频示波仪。',
    )

    # 4. Token Monitor (+5 flagship MIT complex animations)
    tm = projects['token-monitor']
    _add(
        tm, 'recap-particle-theatre', 'GPU 粒子星云变形剧场', 'webgl-particles',
        [('src/electron/renderer/dashboard/recap/engine.js', 'exposeRecapEngine', 'FLIGHT_SECONDS = 1.9')],
        effect='数千发光粒子在星云球体、数据环轨、螺旋星系与高速隧道四幕间无积分纯函数变形飞行，叠加多层辉光扩散与速度拖影。',
        trigger='点击切换四幕阵型（球体/环轨/螺旋/隧道）或拖动视角旋转，实时触发 1.9 s 错峰飞行。',
        start={'formation': 'sphere'},
        end={'formation': 'ring / spiral / tunnel'},
        timing={'duration_ms': None, 'easing': None},
        properties={'flight_seconds': 1.9, 'stagger_seconds': 0.95, 'run_on': 8, 'run_seconds': 3.2, 'bloom_levels': 6, 'smear_parts': 6},
        mechanism='每颗粒子位置是距上次切换时间的纯解析函数（无逐帧积分漂移），隧道离场粒子继续绕环 8 圈减速刹车；原版采用 WebGL2 + 6 级 RGBA16F Bloom，本演示以 WebGL2 加法着色器粒子与速度拖尾重建（无 GPU 时自动回退 Canvas 2D）。',
        interrupt='任意时刻切换阵型即时从当前解析快照出发，绝不瞬移或炸飞。',
        accessibility='减动模式下定格清晰静态星座，支持按钮直接切换章节。',
        performance='GPU 单次绘制调用，离屏与隐藏标签页自动停帧。',
        use='年度回顾、数据故事开场与产品主视觉互动舞台。',
        avoid='低电量常驻小组件或文字密集设置表单背景。',
    )
    _add(
        tm, 'activity-skyline-3d', '软 3D 熏黑水晶活跃天际线', 'visualization',
        [('src/electron/renderer/dashboard/activitySkyline3d.js', 'exposeActivitySkyline3d', 'MIN_PITCH = 0.22')],
        effect='零 WebGL 依赖纯 Canvas 2D 投影 53×7 柱状晶体活跃天际线，支持惯性轨道拖拽、滚轮缩放与三机位（等轴/天际/俯视）平滑切换。',
        trigger='在画布内拖拽旋转视角、切换预设机位或悬停柱体查看当日模拟用量。',
        start={'preset': 'iso'},
        end={'preset': 'skyline / top / free orbit'},
        timing={'duration_ms': None, 'easing': None},
        properties={'min_pitch': 0.22, 'max_pitch': 1.34, 'min_zoom': 0.65, 'max_zoom': 2.35, 'max_height': 3.55, 'min_height': 0.52},
        mechanism='按相机俯仰与偏航构建正交/透视投影矩阵，对每根棱柱执行解析面剔除与画家算法深度排序，叠加 4 档水晶通透高光与惯性角速度阻尼。',
        interrupt='拖拽即刻打断机位过渡并接管视角；双击或切机位平滑回归。',
        accessibility='提供三个机位按钮与减动瞬切模式，无需依赖纯鼠标拖拽。',
        performance='纯 2D 路径批量绘制，免除 WebGL 上下文上限问题。',
        use='贡献热力图立体化、年度活跃回顾与仪表盘视觉焦点。',
        avoid='需精确数值横向对比的财务审计表（应附带二维表格）。',
    )
    _add(
        tm, 'recap-invite-particle-gather', '字形六边形点阵聚拢粒子', 'canvas-particles',
        [('src/electron/renderer/recapInvite.js', 'GATHER_MS', 'GATHER_MS = 1800')],
        effect='以 4× 离屏画布采样目标字形生成六边形晶格点阵与边缘高亮，数千微粒在 1800 ms 内带正弦漂移汇聚成清晰发光字符。',
        trigger='点击切换词组或重播聚拢，鼠标划过画布可轻轻扰动附近粒子。',
        start={'phase': 'dispersed'},
        end={'phase': 'glyph lattice'},
        timing={'duration_ms': 1800, 'easing': None},
        properties={'gather_ms': 1800, 'sample_scale': 4},
        mechanism='离屏 4 倍超采样字符轮廓并识别四邻域边缘点赋予更亮高光，每颗微粒沿个体延迟曲线飞入目标晶格并保留微弱呼吸闪烁。',
        interrupt='中途切换词组直接以当前位置作起点重聚，平滑无跳闪。',
        accessibility='隐藏装饰画布并提供等义文字读数，减动模式下直接呈现完整稳定点阵。',
        performance='粒子数量随视口自限，隐藏页面暂停 rAF。',
        use='功能邀请卡、徽章解锁与里程碑数字揭示。',
        avoid='需要可选中复制的正文标题。',
    )
    _add(
        tm, 'quota-reset-and-ghost-drain', '配额同步回满与幽灵残影衰减', 'progress',
        [
            ('src/electron/renderer/limits/resetMotion.js', 'FULL_PERCENT', 'FULL_PERCENT = 99.5'),
            ('src/electron/renderer/limits/resetAnimator.js', 'GLOW_MS', 'GLOW_MS = 700'),
        ],
        effect='扣减配额时留下一条缓慢追赶的幽灵残影条直观表达消耗量；周期重置时多行同步按动态时长（900 + 7×Δ）平滑回满并在到达前 252 ms 点亮完成辉光。',
        trigger='点击模拟消耗看幽灵衰减，或点击周期重置观察同步回满与 700 ms 完成光晕。',
        start={'remaining_pct': 34},
        end={'remaining_pct': 100},
        timing={'duration_ms': {'glow': 700, 'glow_lead': 252}, 'easing': {'refill': 'cubic-bezier(0.333, 0.667, 0.667, 1)'}},
        properties={'full_percent': 99.5, 'duration_slope_ms_per_pct': 7, 'glow_ms': 700, 'glow_lead_ms': 252},
        mechanism='同一组配额行共享 groupDurationMs 保证齐步抵达 100%；完成辉光提前 252 ms 触发避免停顿感；扣除值由幽灵副条延迟滞后收拢。',
        interrupt='重置动画途中再次发生更新立即捕获当前进度无缝衔接。',
        accessibility='文本读数与进度条同步更新，减动模式下直接跳至目标值且禁用辉光。',
        performance='纯 transform: scaleX 与 opacity，零宽度重排。',
        use='API 配额表、体力条、信用额度与任务缓冲指示器。',
        avoid='对瞬时误差零容忍且禁止缓动的硬件报警条。',
    )
    _add(
        tm, 'pointer-drag-reorder-engine', '三模式指针拖拽重排引擎', 'gesture',
        [('src/electron/renderer/rowDragController.js', 'DEFAULT_DRAG_THRESHOLD', 'DEFAULT_DRAG_THRESHOLD = 4')],
        effect='同一套纯几何指针求解器同时驱动纵向列表、横向条带与折行 Flex 网格三模式平滑拖拽重排，超过 4 px 门槛才激活以免误吞点击。',
        trigger='切换排列模式（纵向/横向/折行网格），直接拖拽卡片重新排序或点击随机洗牌。',
        start={'order': 'initial'},
        end={'order': 'reordered'},
        timing={'duration_ms': None, 'easing': None},
        properties={'drag_threshold_px': 4, 'modes': ['y', 'x', 'grid']},
        mechanism='在滚动容器内容空间内一次快照全部条目矩形与 grabOffset，避免展开行折叠或自动滚动导致光标偏移；非拖拽兄弟项以 transform 实时让位。',
        interrupt='松手、Cancel 或 Esc 即刻提交或无损回滚到快照顺序。',
        accessibility='每项支持键盘方向键调序并实时播报新序号，减动模式下无过渡瞬移。',
        performance='快照仅在 drag start 读取一次布局，拖拽中纯 transform 零回流。',
        use='仪表盘卡片编排、设置列表优先级排序与快捷栏自定义。',
        avoid='万级虚拟列表未分页场景。',
    )
