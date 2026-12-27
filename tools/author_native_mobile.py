"""Pinned native studies. Browser adaptations are authored separately in demos/native_mobile.py."""
from build import project, animation, component, source, text_file, dump
from author_web import describe

DAY='2026-12-28'
def native(pid,title,sha,date,count,year,version,meta,platforms,stack,overview,paths):
    url='https://github.com/Ramotion/'+pid
    p=project(pid,'source-repositories/'+pid,url,sha,version,platforms,stack,overview,paths)
    owner=f'Copyright (c) {year} Ramotion'
    assert version in text_file(p['root'],meta)
    assert owner in text_file(p['root'],'LICENSE')
    notes=f'默认分支 master 浅克隆，git fsck --full 通过，共 {count} 个 Git blob。仅检查源码与配置，未构建上游。'
    p.update(license='MIT',analysis_date=DAY,omit_source_text=True,
        legal=owner+'。根目录 LICENSE 为 MIT。分发上游源码或其重要部分须附版权及完整许可。部分源文件另有个人署名，复用时保留原头部并单独核实素材权利。演示为独立浏览器重写，未复制上游字体、插图、图标和商标。',
        metadata=dict(name=title,branch='master',version_source=meta,priority_modules=paths['ui']),
        initial_review=dict(branch='master',commit=sha,commit_date=date,verified_blobs=count,notes=notes),
        scan_extensions=['.swift','.kt','.java','.xml','.plist','.gradle','.podspec','.md','.storyboard','.h','.m'],
        extra_patterns={'native-motion':r'CABasicAnimation|CATransaction|UIView.animate|duration|[Gg]esture|[Tt]ouch|ValueAnimator|Interpolator|[Mm]etaball|[Cc]ircle|[Tt]ransition|[Cc]onstraint|[Cc]anvas'},
        animation_footer='与组件共用独立 Web 示例。原生 SDK 未运行，具体差异见 HTML 示例元数据。')
    dump('projects/'+pid+'/references/acquisition.json',dict(repository=url,commit=sha,commit_date=date,branch='master',project=pid,license='MIT',date=DAY,notes=notes))
    return p

def fluid():
    kt='fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt'
    xml='fluid-slider/src/main/res/values/attrs.xml'
    p=native('fluid-slider-android','Fluid Slider','20ff3c9bc3e78ded1628053b6f1781ebca4e598d','2020-04-07T09:58:06+03:00',65,2017,'0.3.1','fluid-slider/build.gradle',
      ['Android'],['Kotlin','Android View','Canvas','ValueAnimator'],
      '数值标签在未操作时嵌入滑条。按住后浮起，液滴连接跟随手指移动，松开时回落。最低 API 16。',
      dict(ui=[kt],motion=[kt],theme=[xml,kt]))
    def k(symbol,needle=None):return source(p,kt,'FluidSlider.'+symbol,needle or symbol)
    size=k('Size','enum class Size');style=k('defaults','const val COLOR_BAR');tim=k('duration','const val ANIMATION_DURATION')
    init=k('init','desiredWidth =');dim=k('onSizeChanged','override fun onSizeChanged')
    pos=k('position','var position =');draw=k('onDraw','override fun onDraw')
    touch=k('onTouchEvent','override fun onTouchEvent');bridge=k('drawMetaball','private fun drawMetaball')
    show=k('showLabel','private fun showLabel');hide=k('hideLabel','private fun hideLabel')
    rise=k('geometry','const val METABALL_RISE_DISTANCE');spread=k('spread','const val TOP_SPREAD_FACTOR')
    refs=[size,style,tim,init,dim,pos,draw,touch,bridge,show,hide,rise,spread,k('text','const val TEXT_SIZE'),k('density','textSize = a.getDimension'),
        source(p,xml,'FluidSlider','declare-styleable'),source(p,'fluid-slider/build.gradle','minSdkVersion')]
    describe(p,refs,[
      ('bar.normal',56,'dp','默认条高 H',size),('bar.small',40,'dp','小号条高',size),
      ('bar.color','#6168E7','sRGB','不透明底条与液滴',style),('bubble.surface','#FFFFFF','sRGB','数值圆片',style),
      ('bubble.ink','#000000','sRGB','数值',style),('bar.ink','#FFFFFF','sRGB','两端标签',style),
      ('bar.radius',2,'dp','条圆角',k('BAR_CORNER_RADIUS')),('bar.top',1.5,'H','条顶部留空',k('BAR_VERTICAL_OFFSET')),
      ('label.insetTotal',10,'dp','圆片直径相对 H 的减量',k('LABEL_CIRCLE_DIAMETER')),
      ('label.size',12,'dp','默认字号按 density 换算',k('TEXT_SIZE')),
      ('bar.textOffset',8,'dp','两端文字内距',k('TEXT_OFFSET')),('value.initial',.5,'ratio','初始位置',k('INITIAL_POSITION')),
      ('bubble.travel',1.1,'H','气泡目标升高',rise),('bubble.time',400,'ms','升降单程默认值',tim)],
      '分析：把读数移到手指上方，可以在修改连续数值时维持反馈。视觉核心是轨道、连接颈和外圆共色，数值圆片随外圆同步。无需复制宿主页面。',
      '默认靛蓝底条，白色两端数字，白底黑字气泡。XML 提供 bar_color、bubble_color、bar_text_color、bubble_text_color，核心路径未按深浅模式自动换色。',
      '默认 12 × density 像素，不是 scaledDensity。两端默认 0 与 100。气泡优先使用 bubbleText，否则把 position × 100 向零取整。大字号、长单位需另测。',
      '单 View 依次绘制底条、端点文字、液滴和读数。尺寸改变时缓存矩形。未发现响应断点或方向切换逻辑。\n\n期望宽 4H、高 2.5H，条顶 1.5H。有效行程 W−H，中心 x=H/2+(W−H)p。建议限制 W>H，防止映射失效。父容器压低高度时需检查上沿裁切。',
      '抗锯齿填充，2dp 圆角。连接采用 Path 的两条三次曲线，无需实时模糊。OutlineProvider 只描述边界，阴影取决于宿主。',
      '核心用文本和几何图形，不依赖图标字体。圆形标签外径 H−10dp，数字居中。',
      'XML 属性或 Kotlin 构造器 → 尺寸与 Paint → RectF 缓存 → onTouchEvent → position 和 ValueAnimator → invalidate → onDraw。监听器宜只分派轻量状态变化。',
      '按下需落在底条内。触点在滑块方形热区以外时先跳转，再通知开始跟踪。拖动按增量更新。UP 和 CANCEL 均结束跟踪、回收标签、调用 performClick 并允许父容器恢复拦截。')
    component(p,'fluid-slider','液滴数值滑条',refs,use='范围明确、需要拖动时读数的连续选择',
      structure='FluidSlider → 底条与端点 → 路径及同色外圆 → 内圆与数字',
      parameters='H 默认 56dp，可选 40dp。有效范围 0 至 1，默认 0.5。内圆直径比条高少 10dp。',
      states='默认嵌入，按下抬升，移动更新读数，释放或取消回落。未见独立悬停、禁用、焦点和选中绘制分支。示例额外支持方向键。',
      api='position、duration、bubbleText、startText、endText 和颜色。beginTrackingListener、positionListener、endTrackingListener。',
      behavior='使用相对位移避免抓住滑块边缘后跳值。上下运动改变纵坐标，水平输入同时改变四个矩形的中心横坐标。',
      migration='把位置和抬升量分开保存。重新按下时取消旧时钟，从当前高度开始。区分结束跟踪和确认操作。',
      example='在已有 Android Context 中创建 val slider = FluidSlider(context, FluidSlider.Size.NORMAL)，设置 slider.position = 0.35f，并由宿主加入布局。',
      avoid='精确财务输入、不可撤销提交、无上方空间或宽度不超过条高的容器。',related=['fluid-slider-android.animation.bubble-lift','fluid-slider-android.animation.metaball-bridge'])
    a11y='未发现控件级减少动态分支。示例遵循 prefers-reduced-motion，保留即时读数并增加滑块语义和键盘操作。'
    animation(p,'bubble-lift','数值气泡超调与回落','gesture',[tim,touch,show,hide,rise,init],
      effect='按住后读数上冲再停稳，松开或取消后返回底条。',trigger='底条内 ACTION_DOWN，随后 ACTION_UP 或 ACTION_CANCEL',
      start=dict(top='1.5H'),end=dict(held='0.4H',released='1.5H'),
      timing=dict(duration_ms=400,easing=dict(rise='OvershootInterpolator()',fall=None),fall_note='未指定，依赖 ValueAnimator 默认值'),
      properties=dict(travel_h=1.1,bar_top_h=1.5,anchor='当前 rectTopCircle.top',duration_override='duration 的绝对值'),
      sequence=[dict(event='down',to='barTop−1.1H',duration_ms=400),dict(event='up/cancel',to='barTop',duration_ms=400)],
      mechanism='每次读取实际 top 创建 ValueAnimator。数值圆片保持相对外圆的固定纵向内距。上升显式超调，回落使用平台默认。分析：短暂越过终点能区分按下与松开。浏览器按 Android 14 参考曲线计算，见项目交互说明。',
      interrupt='两个函数只持有局部动画对象。快速松手时旧更新回调可能继续写同一矩形。示例只保留一条活动时间轴，重触发从当前值重新定向。',accessibility=a11y,
      performance='UI 线程逐帧更新矩形并请求重绘。没有逐帧 requestLayout。高频点击应跟踪并取消前一动画，控件卸载时清理。',
      use='手指会遮住读数的滑条',avoid='标签空间受限或需要文本编辑',gesture='水平拖动不重置垂直时钟。松开时不等待抬升结束。')
    animation(p,'metaball-bridge','双圆液桥随动变形','geometry',[bridge,spread,draw,init,rise,touch,k('relativeDrag','val newPos =')],
      effect='滑条上沿与浮起的读数之间形成连续收窄的连接，横拖时整体跟手。',
      trigger='气泡高度或 position 变化使 onDraw 重绘',start=dict(lift=0,bridge='隐藏'),end=dict(lift='1.1H',bridge='连接到条顶'),
      timing=dict(duration_ms=None,easing=None,driver='高度继承 bubble-lift，水平直接跟手'),
      properties=dict(lower_diameter_h=25,upper_diameter_h=1,max_distance_h=15,top_spread=.4,bottom_start=.25,bottom_end=.1,handle=2.4),
      sequence=[dict(condition='d ≤ |R−r| 或 d > 15H',paint='跳过液桥和外圆'),dict(condition='其余',paint='两侧三次曲线与上圆，再画内圆及读数')],
      mechanism='下方辅助圆半径 12.5H，上圆半径 0.5H。按抬升量除以 1.1H 并截断得到进度，底部扩散系数由 0.25 收到 0.1。相交时从余弦定理求夹角，分离时交角取零。按两圆切向生成控制柄，柄长受连接距离限制。补偿底端到条顶的间距后填充。分析：只靠模糊难以维持同样的清晰边缘。',
      interrupt='几何没有独立生命周期，下一帧直接取最新矩形。边界跳过时仍绘制读数。',accessibility=a11y,
      performance='Canvas 重用 Path 和 Paint。向量转 Pair、List 和三角运算在热路径，建议把对称点改为标量并缓存只与高度有关的几何。',use='宽底条到小圆的弹性连接',avoid='任意非圆形图块融合',
      gesture='按下热区之外先跳到绝对位置，后续按 Δx/(W−H) 累加并夹到 [0,1]，不引入惯性。')
    url='https://github.com/aosp-mirror/platform_frameworks_base/blob/android-14.0.0_r1/core/java/android/'
    body,refs=p['docs']['interactions/overview.md']
    p['docs']['interactions/overview.md']=(body+'\n\n## 浏览器曲线参考（adapted）\n\n示例以 Android 14 标签为参照。令 t 为单程归一化进度、u=t−1。上升采用 1+u²(3u+2)，回落采用 (1−cos(πt))/2。前者张力 2 和后者默认插值器来自平台实现，未实测所有 Android 版本。见 [OvershootInterpolator]('+url+'view/animation/OvershootInterpolator.java)、[ValueAnimator]('+url+'animation/ValueAnimator.java) 和 [AccelerateDecelerateInterpolator]('+url+'view/animation/AccelerateDecelerateInterpolator.java)。',refs)

def paper():
    p=native('paper-onboarding','Paper Onboarding','6d11dda69156f90aa4df10692b8c5d8b6b7bf1ca','2021-01-26T13:11:32+03:00',83,2016,'6.1.5','paper-onboarding.podspec',
      ['iOS','tvOS'],['Swift','UIKit','Core Animation','Auto Layout'],
      '由分页点发起的引导页换色。背景扩散、分页选中与内容交替分别计时。Podspec 声明 iOS 8.0、tvOS 9.0 起，未验证目标设备兼容性。',
      dict(ui=['Source/PaperOnboarding.swift','Source/PageView','Source/OnboardingContentView'],motion=['Source/FillAnimationView','Source/PageView','Source/OnboardingContentView'],theme=['Source/PaperOnboardingDataSource.swift','PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift']))
    files=dict(root='PaperOnboarding',data='PaperOnboardingDataSource',delegate='PaperOnboardingDelegate',gesture='GestureControl/GestureControl',page='PageView/PageView',
      fill='FillAnimationView/FillAnimationView',item='PageView/Item/PageViewItem',track='PageView/PageContainerView/PageContainer',
      content='OnboardingContentView/OnboardingContentView',card='OnboardingContentView/Item/OnboardingContantViewItem')
    def s(key,sym,needle=None):return source(p,'Source/'+files[key]+'.swift',sym,needle or sym)
    def demo(sym,needle):return source(p,'PaperOnboardingDemo/PaperOnboardingDemo/ViewController.swift',sym,needle)
    root=s('root','PaperOnboarding.currentIndex','func currentIndex(');tap=s('root','tapAction','func tapAction(')
    bg=s('fill','fillAnimation','func fillAnimation(');color=s('fill','createCircleLayer','func createCircleLayer(')
    expand=s('fill','animationToRadius','func animationToRadius(');stop=s('fill','animationDidStop','func animationDidStop(')
    data=s('data','onboardingPageItemColor','return .white');small=s('data','onboardinPageItemRadius','return 8');big=s('data','onboardingPageItemSelectedRadius','return 22')
    layout=s('page','PageView.duration','var duration: Double');location=s('page','positionItemIndex','func positionItemIndex(')
    offset=s('page','moveContainerTo','func moveContainerTo(');part=s('page','PageView.currentIndex','duration: duration * 0.5')
    select=s('track','currenteIndex','func currenteIndex(');resize=s('track','animationItem','func animationItem(')
    item=s('item','animationSelected','func animationSelected(');lw=s('item','PageViewItem.init','lineWidth: CGFloat = 3')
    layers=s('item','circleBackgroundAnimation','func circleBackgroundAnimation(')
    body=s('content','Constants','static let dyOffsetAnimation');current=s('content','currentItem','func currentItem(')
    enter=s('content','showItemView','func showItemView(');exit=s('content','hideItemView','func hideItemView(')
    image=s('card','informationImageWidthConstraint','$0.constant = 188');gap=s('card','titleCenterConstraint','$0.constant = 50')
    alpha=s('page','PageView.alpha','pageView.alpha = 0.4');margin=s('root','pageViewBottomConstant','pageViewBottomConstant: CGFloat = 32')
    title=demo('titleFont','static let titleFont');subtitle=demo('descriptionFont','static let descriptionFont')
    palette=[demo('demo.page'+str(i+1),k) for i,k in enumerate(['red: 0.40, green: 0.56','red: 0.40, green: 0.69','red: 0.61, green: 0.56'])]
    refs=[root,tap,data,small,big,layout,offset,part,select,resize,item,lw,alpha,margin,body,image,gap,title,subtitle,*palette,
        s('gesture','swipeLeft','swipeLeft.direction'),s('delegate','enableTapsOnPageControl','Bool { return true }'),s('page','PageView.height','$0.constant = 30'),source(p,'paper-onboarding.podspec','deployment_target')]
    describe(p,refs,[
      ('page.activeRadius',22,'pt','默认选中外半径',big),('page.idleRadius',8,'pt','默认未选中外半径',small),
      ('page.stroke',3,'pt','圆环线宽',lw),('page.color','white','UIColor','默认描边与已访问填色',data),
      ('page.alpha',.4,'ratio','分页视图整体透明度',alpha),('page.gap',20,'pt','项间净距',layout),
      ('page.bottom',32,'pt','默认距底部',margin),('content.image',188,'pt','信息图默认边长',image),
      ('content.titleGap',50,'pt','图底到标题顶部初始间距',gap),('content.displacement',110,'pt','说明底约束变化量',body),
      ('demo.title',36,'pt','Demo 标题 Nunito-Bold，失败回退系统粗体',title),('demo.body',14,'pt','Demo 说明 OpenSans-Regular，失败回退系统字体',subtitle),
      *[('demo.page'+str(i+1),v,'UIColor RGBA','Demo 页背景，非组件内置主题',palette[i]) for i,v in enumerate(['0.40 0.56 0.71 1','0.40 0.69 0.71 1','0.61 0.56 0.74 1'])]],
      '分析：页面切换的起点由下一枚分页点决定。点的尺寸、图形与已访问填色同时提示当前位置和前进方向。迁移宜保留分轨时长与起点关系，文案和插图可按产品替换。',
      'OnboardingItemInfo 注入每页背景、标题和说明色。Demo 用蓝、青、紫三页及白字。分页颜色默认白色。核心未提供统一深色切换，宿主需检查浅背景对比度。',
      '字体由数据源提供。Demo 默认 36pt 粗体和 14pt 正文，均有系统字体回退。示例缩小字号以适配画廊，未打包上游字体。长文和动态字号需单独测试。',
      '全幅 FillAnimationView 在底部。内容层把插图、标题、说明作为组居中。PageView 底部承载 PageContainer。左右滑动通过手势层识别。未见显式横屏断点。\n\n默认图 188pt 方形，图文间距 50pt，标题与说明相隔 10pt。分页条高 30pt，选中直径 44pt，可能超出条的命中区域。小视口先检查图文避让和安全区。',
      '背景为纯色形状层。扩张圆启用 shouldRasterize，路径持续变化时不保证缓存命中。分页层整体 alpha 0.4，无需模糊。','数据源分开提供信息图和 pageIcon。后者在选中圆中按比例适配，未选中时淡出。缩略图不宜替代完整语义标签。',
      'PaperOnboarding 协调数据源、手势和 CATransaction。FillAnimationView 更新路径，PageView 分派点与容器变化，OnboardingContentView 管理新旧内容和约束。',
      '滑动是离散方向事件。点击要求 delegate.enableTapsOnPageControl 为 true，默认实现返回 true。tapAction 在调用 currentIndex 之后再次调用 will 回调，业务计数需防重复。超过末页进入离开回调，负索引不切页。')
    component(p,'intro-pages','扩散式引导分页',refs+[bg,enter],use='少量引导页、逐项介绍',structure='PaperOnboarding → 背景填充层、图文层、分页容器和手势层',
      parameters='默认分页半径 8/22pt，间隔 20pt，页背景与字体由数据源注入。',
      states='未选空心，选中放大并显示图标。前进时原选中点填色，后退时清空原点。点击受代理开关限制，未见独立悬停、焦点或按下皮肤。',
      api='dataSource、delegate、currentIndex(_:animated:)。通过 onboardingWillTransitonToIndex、onboardingDidTransitonToIndex 和离开回调通知宿主。',
      behavior='有效索引先通知即将切换并写状态，再发起三个并发轨道。事务完成后通知完成。手势没有与进度一一映射。',
      migration='先记录目的点位置，再移动指示器。一次更新只分配一个代次，清理旧轨道，保证最后一次选择生效。',
      example='已有数据源 source 与代理 handler 时，给 PaperOnboarding(pageViewBottomConstant: 32) 实例设置 dataSource、delegate，再调用 view.currentIndex(1, animated: true)。需提供至少两页。',
      avoid='要求跟手预览、频繁随机跳转或复杂滚动表单。',related=['paper-onboarding.animation.point-flood','paper-onboarding.animation.page-focus','paper-onboarding.animation.content-exchange'])
    a11y='未见完整的系统减少动态分支。animated:false 仍会走背景动画，内容和点的部分实现忽略此标志。示例禁用全部过渡，并补充键盘与读数。'
    animation(p,'point-flood','目标分页点向外扩色','transition',[root,location,bg,color,expand,stop],
      effect='新页面颜色从目标点附近扩展到整个画面。',trigger='有效索引且能换算目标图标坐标',start=dict(radius_pt=1),end=dict(radius='max(W,H) × 1.5',layer='移除临时圆'),
      timing=dict(duration_ms=500,easing='CAMediaTimingFunction.easeIn'),properties=dict(radius_factor=1.5,shape='CAShapeLayer.path',rasterize=True),
      sequence=['换算目标 imageView 的点','创建半径 1pt 的圆','与分页和内容轨道同时启动','结束后提交纯色并移除图层'],
      mechanism='positionItemIndex 在轨道移动前调用 imageView.convert(imageView.center, to: onView)。以该点为圆心，CABasicAnimation 插值 path。分析：用长边 1.5 倍覆盖视图内部任意点到远角的理论上限，视图外的点不适用。',
      interrupt='animationDidStop 没有检查 finished 标志。连续触发会创建并行临时层。示例用代次阻止旧完成回调覆写最终底色。',accessibility=a11y,
      performance='路径插值与大面积覆盖可能增加离屏渲染，shouldRasterize 需测缓存失效率。结束后立即清除临时层。',use='目标位置明确的整页主题变化',avoid='视图外目标、低对比闪变或大面积半透明媒体',
      gesture='识别方向后一次性推进，点击取目标索引。')
    p['animations'][-1][1]['transform_origin']='移动前目标图标的坐标换算结果'
    animation(p,'page-focus','分页点扩径与轨道平移','navigation',[layout,part,offset,select,resize,item,layers,lw,small,big,alpha],
      effect='旧点缩小，新点放大显出图标，分页轨道继续移动。',trigger='有效索引变化',start=dict(radius_pt=8,icon_alpha=0),end=dict(radius_pt=22,icon_alpha=1),
      timing=dict(duration_ms=dict(track=700,item=350),delay_ms=0,easing=dict(size='curveEaseOut',color='easeInEaseOut',track=None,path=None)),
      properties=dict(stroke_pt=3,gap_pt=20,item_factor=.5,alpha=.4),sequence=['0ms 同时启动','350ms 点尺寸与图标轨结束','700ms 容器位移结束'],
      mechanism='变化圆的直径约束从 16 到 44pt，描边路径半径减去线宽的一半。图标 alpha、圆形路径、填色并行。按 n 页、选中半径 R、间隔 g 和索引 i，容器中心偏移为 ((n+1)R+(n−1)g)/2 − R − (R+g)i。分析：先完成选中反馈，再让运动停稳。',
      interrupt='索引不变会跳过点切换。前进时仅旧点填色，后退清空旧点，跳页不保证所有之前的点都已填充。路径用 forwards 且未自动移除。',accessibility=a11y,
      performance='直径与中心约束触发布局，审查快速往返时形状层动画累积。大量页宜改为可见窗口。',use='少量离散步骤',avoid='数十个紧密排列的步骤')
    animation(p,'content-exchange','图文短退长入','presence',[root,current,body,enter,exit,gap,image],
      effect='新图文出现时旧内容迅速淡掉，标题和说明的相对距离也发生变化。',trigger='创建目标内容项',start=dict(in_alpha=0,out_alpha=1),end=dict(in_alpha=1,out_removed=True),
      timing=dict(duration_ms=dict(show=800,hide=200),delay_ms=0,easing='curveEaseOut'),
      properties=dict(offset_pt=110,title_show_divisor=2,title_hide_multiplier=1.3),
      sequence=['起点同时挂载新旧项','200ms 清退旧视图','800ms 新项完成'],
      mechanism='入场先把说明底约束设为 110、标题间距减半并布局，再动画到 0 与原间距。退场把说明底约束减 110、标题间距乘 1.3 并淡出。110pt 是约束量，不能直接当作整组的屏幕位移。分析：减少两段正文同时可见的时间。',
      interrupt='每次新建 item，旧项在完成回调移除。快速翻页需关注多代内容重叠。独立示例只保留当前项与最近一条退场项。',accessibility=a11y,
      performance='每次构造新视图并 layoutIfNeeded，图片解码和布局可能抢占主线程。提前准备相邻页，动态字号变化后重新量尺寸。',use='简短插图说明',avoid='要求精确还原滚动位置的长内容')

def build_native_mobile():
    fluid()
    paper()
