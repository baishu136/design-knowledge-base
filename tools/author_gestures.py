"""Source-anchored Web navigation and gesture studies."""
from author_web import create,describe,motion,component,source

def build_gestures():
    base='packages/embla-carousel/'
    folder=base+'src/components/'
    p=create('davidjerleke/embla-carousel','c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd','2026-12-25T09:54:40+01:00',3678,
        'Embla Carousel','9.0.0-rc04','Copyright (c) David Jerleke.',['TypeScript','DOM','requestAnimationFrame'],
        '无预设皮肤的轮播引擎。固定步长模拟与绘制插值分离，提供吸附导航与边缘回拉。分析的是 v9 候选版。',
        dict(ui=[folder+'EmblaCarousel.ts',folder+'SlideFocus.ts'],motion=[folder],theme=[]),'master',
        version_file=base+'package.json',license_file='LICENSE',analysis_date='2026-12-28')
    def ref(name,needle):return source(p,folder+name+'.ts',name+'.'+needle.strip(),needle)
    opts=ref('Options','export const defaultOptions')
    nav=ref('EmblaCarousel','function goTo(')
    seek=ref('ScrollBody','function seek(')
    rest=ref('ScrollBody','function settled(')
    bounds=ref('ScrollBounds','const pullBackThreshold')
    fixed=ref('Animations','const fixedTimeStep')
    frame=ref('ScrollAnimator','function render(')
    friction=ref('Engine','const friction =')
    drag=ref('DragHandler','const goToNextThreshold')
    finger=ref('DragHandler','function move(')
    release=ref('DragHandler','function up(')
    speed=ref('DragTracker','const logInterval')
    refs=[opts,nav,drag,finger,release,speed,seek,rest,bounds,fixed,frame,friction,ref('Translate','return `translate3d'),ref('ScrollTo',"createEvent('select'"),ref('SlideFocus','export function SlideFocus(')]
    describe(p,refs,[
        ('snap.align','center','enum','默认吸附对齐',opts),('snap.contain','trimSnaps','enum','修剪边界吸附点',opts),
        ('snap.duration',25,'coefficient','程序导航分母，非毫秒',opts),('snap.friction',.68,'ratio','基础速度保留率',friction),
        ('drag.clickThreshold',10,'px','拖动时抑制点击',opts),('drag.history',170,'ms','手势采样窗口',speed),
        ('drag.duration',.75,'coefficient','按住移动时的分母',finger),('drag.friction',.3,'ratio','拖动速度保留',finger),
        ('edge.pullback',10,'% viewport','回拉前目标与位置的差',bounds),('edge.tolerance',50,'% viewport','阻尼归一化尺度',bounds),
        ('physics.rate',60,'Hz','积分步频',fixed),('physics.settle',.001,'px','目标与插值位置距离',rest)],
        '分析：核心辨识度来自对齐、直接操控和停稳节奏。滑块几何由宿主提供。v9 候选版使用 goToNext 等 API，迁移其他版本先核实方法。',
        '引擎未定义主题色。建议用宿主的选中与焦点语义色标出当前位置，同时提供文本页码。',
        '核心没有字号或字体层级。宿主负责标题与辅助内容，字体加载引起尺寸变化时需重测。',
        'viewport → container → slides。默认水平、LTR、居中、非循环。trimSnaps 会调整首末吸附点。断点与纵轴由宿主配置。\n\n页宽、间距、边距来自宿主 DOM。示例一页占满视口，保留内侧视觉间隔。10px 点击保护不能当成翻页距离。',
        '轨道通过 translate3d 移动。背景、圆角、投影和裁切由宿主 CSS 决定。','核心未规定图标。示例使用文字按钮，首末端禁用不可达方向。',
        'EmblaCarousel.goTo → ScrollTo → ScrollBody。ScrollAnimator 先更新边界和模拟位置，再插值提交 Translate。select 和 settle 分属选中与停稳两个时点。',
        '主轴拖动由 DragHandler 判定，DragTracker 估算末段速度。触摸跨轴交给页面，焦点移动另有 SlideFocus 路径。避免把 select 当作动画已结束。')
    component(p,'snap-rail','吸附式轮播轨道',refs,use='有限页卡、轮播导航',structure='裁切窗口 → 单条轨道 → 可测量子页，翻页按钮在外部',
        parameters='水平居中，非循环。默认 duration 为 25，物理步频 60Hz。',states='按下中断途中的导航，拖动后释放吸附。选中与停稳分开。焦点由 SlideFocus 协作，悬停与禁用外观由宿主决定。',
        api='align、axis、duration、dragFree、loop。goToNext、goToPrev、goTo。监听 select、settle。',behavior='导航调整目标索引。拖动提供位移，释放速度参与选择下一吸附点。',
        migration='先适配测量与焦点，再接手势。将物理时钟与渲染帧率分开。',example='const api = EmblaCarousel(viewport, { loop: false })，然后调用 api.goToNext()。卸载调用 api.destroy()。',
        avoid='不保留稳定页节点的虚拟长列表。',related=['embla-carousel.animation.snap-seek','embla-carousel.animation.edge-return'])
    a11y='未在所查求解路径发现自动减少动态分支。goTo 支持 instant。示例在减少动态时直接定位，并提供方向键与按钮。'
    motion(p,'snap-seek','固定步长吸附翻页','navigation',[nav,opts,seek,rest,fixed,friction,frame,drag,speed,release,ref('utils','function factorAbs')],
        dict(formula='离散积分，无固定总时长'),dict(divisor=25,friction=.68,hz=60,epsilon_px=.001,mouse_boost=300,touch_boost=400),
        dict(x='当前轨道位置',v='当前速度'),dict(x='目标吸附点',v='停稳后停止帧循环'),'调用 goToNext 或释放有效滑动',
        '整条轨道带速度向新吸附点靠拢，尾段逐渐停稳。',
        '程序翻页每 1/60s 更新 v = (v + (目标−位置)/25) × 0.68，再累加到位置。显示位置在前后两步间插值。目标距显示位置小于 0.001px 且无按压和越界时可停稳。分析：独立步频减少刷新率改变对节奏的影响。',
        '重复导航改写目标。instant 直接重置位置与速度。手势释放时原库按原始力与实际吸附距离的差异调整分母和摩擦。',a11y,
        '平移通常不需逐帧重排。大量高分辨率页面可能增加纹理成本。后台恢复时避免补算过多历史步。','有限页面导航','要求严格固定时间完成的转场',
        '速度超过 0.1px/ms 且采样未过期才形成甩动。默认吸附模式鼠标乘 300、触摸乘 400，切页力阈值为视口 20% 限制在 50 至 225px。')
    motion(p,'edge-return','非循环边缘阻尼回拉','gesture',[bounds,finger,release,seek,friction,frame],
        dict(formula='随越界距离和速度收敛'),dict(pull_pct=10,tolerance_pct=50,min_ratio=.1,max_ratio=.99,drag_divisor=.75,drag_friction=.3),
        dict(position='目标和当前位置均越过同一侧边缘时的典型情形'),dict(position='最近合法边缘'),'关闭循环并向外拖动首尾页',
        '继续外拉时增量被削弱，释放后恢复有效位置。',
        '非循环下先检查当前位置和目标均越界。取边距除以半个视口，限制在 0.1 到 0.99。目标减去目标与当前位置之差乘该比率。分析：越远越难拉动，手势仍能继续。',
        '松手且目标差小于视口 10% 时把目标夹回边界，恢复分母 25 与基础摩擦。新按压重获控制。',a11y,
        '用缓存的边界做标量运算。resize 需更新尺寸，避免在每次 pointermove 反复量布局。','有明确终点的图集','无限循环或整页返回手势优先的容器',
        '移动中分母 0.75、摩擦 0.3。示例的拉动按钮模拟一次外拖输入，实际拖动也可操作。')

    p=create('timmywil/panzoom','1c8de6bc5d644419f22319243cb013aa2dda9ef7','2026-11-02T10:22:42-05:00',64,
        'Panzoom','4.6.2','Copyright 2016-2019 Timmy Willison',['TypeScript','DOM','CSS transforms','Pointer Events'],
        '平移与缩放控制器。将滚轮、双指和按钮输入映射到统一的内容坐标系。',
        dict(ui=['src/panzoom.ts'],motion=['src/panzoom.ts','src/css.ts','src/pointers.ts'],theme=[]),
        license_file='MIT-License.txt',analysis_date='2026-12-28')
    def ts(name):return source(p,'src/panzoom.ts',name,'function '+name+'(')
    cfg=source(p,'src/panzoom.ts','defaultOptions','const defaultOptions')
    origin=source(p,'src/panzoom.ts','origin',"isSVG ? '0 0' : '50% 50%'")
    css=source(p,'src/css.ts','setTransform','export function setTransform(')
    transition=source(p,'src/css.ts','setTransition',"setStyle(elem, 'transition'")
    point=ts('zoomToPoint');zoom=ts('zoom');wheel=ts('zoomWithWheel');step=ts('zoomInOut');reset=ts('reset');write=ts('setTransformWithEvent')
    refs=[cfg,ts('Panzoom'),ts('pan'),zoom,origin,css,transition,point,wheel,step,reset,write,ts('handleMove'),ts('destroy')]
    describe(p,refs,[
        ('scale.start',1,'ratio','初始倍率',cfg),('scale.min',.125,'ratio','默认下界',cfg),('scale.max',4,'ratio','默认上界',cfg),
        ('scale.step',.3,'log step','按钮指数步进',cfg),('wheel.divisor',3,'divisor','滚轮缩小步进粒度',wheel),
        ('reset.duration',200,'ms','按钮或复位过渡',cfg),('reset.easing','ease-in-out','CSS','平滑过渡',cfg),
        ('origin.html','50% 50%','CSS','HTML 变换中心',origin),('origin.svg','0 0','CSS','SVG 变换中心',origin),('viewport.overflow','hidden','CSS','父容器裁切',cfg)],
        '分析：直接操控时保留指针下的信息。滚轮与按钮分两条路径，前者更新锚点，后者以短过渡表达离散步骤。保留变换次序与坐标约定。',
        '库不绘制底图和按钮。建议在明暗模式下保持焦点标记对比，同时避免把倍率提示放入缩放层。',
        '没有固定字体。图中标签会一起放大，工具栏字号宜保持独立。示例绘图和标签仅作坐标参照。',
        '父容器 → 被变换的 HTML 或 SVG，按钮和倍率输出置于容器外。父层默认隐藏越界区域。\n\n无统一栅格。计算焦点时扣除父边框、内边距和元素外边距。HTML 与 SVG 的原点不同。窗口变化后重测有效区域。',
        'scale 在 translate 前声明，因此内容平移量映射到屏幕时会乘倍率。无内置毛玻璃和投影。','无内置图标。示例以文字按钮和倍率反馈提供可访问替代。',
        'Panzoom 闭包持有 x、y、scale，输入由 handleMove 和可选 wheel 监听驱动。setTransformWithEvent 在动画帧写样式并发送事件，destroy 解除内部绑定。',
        '默认 touchAction 为 none。普通拖动和双指缩放共享指针集合，pinchAndPan 默认关闭。滚轮监听由宿主绑定，需限制拦截范围并负责解绑。')
    component(p,'zoom-viewport','焦点缩放视窗',refs,use='图纸、地图、图片细节查看',structure='裁切视口 → 单个变换层，倍率和工具栏留在视口外',
        parameters='HTML 中心原点，初始 1，默认 0.125 至 4。',states='空闲、按下、单指拖动、双指缩放、按钮过渡。选中和禁用样式由宿主定义。悬停与焦点反馈需另配。',
        api='Panzoom(element, options)。pan、zoom、zoomToPoint、zoomWithWheel、reset、destroy。监听 panzoomchange 等事件。',
        behavior='内部用内容坐标保存平移，滚轮时校正锚点。按钮操作在 transform 之间过渡。',migration='先统一局部坐标和原点，再引入边界与多指输入。保留滚动替代路径。',
        example="const view = Panzoom(layer)；在视口绑定 wheel → view.zoomWithWheel，退出时解绑并调用 view.destroy()。",avoid='长文整页接管滚轮、屏幕阅读器唯一信息入口。',
        related=['panzoom.animation.focal-zoom','panzoom.animation.step-reset'])
    a11y='所查路径未发现系统减少动态判断。按钮和 reset 可传 animate:false。示例提供按钮替代、倍率读数和减少动态分支。'
    motion(p,'focal-zoom','指针锚定滚轮缩放','gesture',[wheel,point,zoom,origin,cfg,css,write,ts('constrainScale')],
        dict(duration_ms=0,mode='animate:false，帧提交时间不固定'),dict(step=.3,divisor=3,min_scale=.125,max_scale=4,html_origin='50% 50%',svg_origin='0 0'),
        dict(scale='s',pan='p'),dict(scale='t',pan='p + q × (1/t − 1/s)'),'指针位于视口内并触发绑定的滚轮事件',
        '放大或缩小，同时修正平移，使指针所指内容尽量保持静止。',
        '普通 HTML 且无额外边界时，q 表示相对于变换中心的指针向量。目标倍率 t = clamp(s × exp(±step/3))。要求 q/s − p 前后相等，即得新平移。scale 写在 translate 前。分析：消除连续追踪同一点时的漂移。',
        '每次按当前状态继续计算，滚轮明确禁用过渡。触达上下限时优先约束倍率。启用 contain 后边界可能限制焦点保持。',a11y,
        '焦点计算读取几何。宿主若在同一轮反复改布局可能强制同步测量。大图放大需评估纹理与清晰度。','精确查看局部细节','完全由浏览器原生滚动接管的页面',
        'deltaY 为零时可以 deltaX 补充。原库还支持多指，示例只实现滚轮和单指平移。')
    motion(p,'step-reset','指数步进与居中复位','navigation',[step,reset,cfg,write,transition,css,zoom],
        dict(duration_ms=200,easing='ease-in-out'),dict(step=.3,initial_scale=1,start_x=0,start_y=0),
        dict(scale='当前倍率',pan='当前偏移'),dict(scale='受限步进结果或 startScale',pan='复位返回受约束起点'),'zoomIn、zoomOut 或 reset，保留调用默认动画选项',
        '点击按钮按比例缩放。复位同时回到初始倍率和起始位置。',
        '按钮将当前倍率乘 exp(±0.3)，默认允许动画。reset 默认强制应用受约束起点。写入 transition 与新 transform 后由浏览器插值。分析：相同点击次数带来可逆的比例变化，触顶截断除外。',
        '重复点击基于逻辑目标累乘。panzoomchange 表示变换提交，不能据此断言 CSS 过渡已经结束。',a11y,
        '复位避免对宽高做逐帧动画。需要等待可见收尾时应同时考虑 transitioncancel、无变化与禁用动画。','工具栏缩放和恢复原图','高频滚轮和持续拖动')
