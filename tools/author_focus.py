"""Focus and annotation studies. Original sources stay outside the knowledge base."""
from author_web import create, describe, component, source
from build import animation

DAY='2026-12-29'

def build_focus():
    driver()
    notation()

def driver():
    base='packages/driver/src/'
    p=create('nilbuild/driver.js','7c442ae7e2722585de297ffe97b6e3e99e951b45','2026-11-14T15:25:18Z',307,'Driver.js','1.14.0',
        'Copyright (c) Kamran Ahmed',['TypeScript','SVG','CSS','DOM','requestAnimationFrame'],
        '在现有页面上移动聚焦区域，并用提示卡说明下一步。重点是目标几何、提示时机和受阻反馈。',
        dict(ui=[base+'popover',base+'renderer'],motion=[base+'overlay',base+'tour'],theme=[base+'styles',base+'core/context.ts']),
        'master',license_file='license',version_file='packages/driver/package.json',analysis_date=DAY,project_id='driver-js')
    p['extra_patterns']['tour-focus']=r'[tT]ransitionStage|[sS]tageCutout|[nN]udge|[tT]ransferHighlight|[oO]wnsTransition|[eE]aseInOutQuad|[fF]ocusStep|[vV]isibleRect|[oO]verlayOpacity|driver-animation-duration'
    def ref(file,sym,needle=None):return source(p,base+file,sym,needle or sym)
    config=ref('core/context.ts','defaults','duration: 400')
    transfer=ref('tour/highlight.ts','transferHighlight','function transferHighlight(')
    midway=ref('tour/highlight.ts','isHalfwayThrough','const isHalfwayThrough')
    stage=ref('overlay/overlay.ts','transitionStage','function transitionStage(')
    shape=ref('overlay/stage.ts','stageCutout','function stageCutout(')
    ease=ref('core/utils.ts','easeInOutQuad','function easeInOutQuad(')
    fade=ref('styles/driver.css','animate-fade-in','@keyframes animate-fade-in')
    tip=ref('styles/popover.css','.driver-popover','.driver-popover {')
    font=ref('styles/popover.css','title','font-size: 19px')
    copy=ref('styles/popover.css','description','font-size: 14px')
    shake=ref('styles/driver.css','driver-nudge-shake','@keyframes driver-nudge-shake')
    flash=ref('styles/driver.css','driver-nudge-flash','@keyframes driver-nudge-flash')
    gate=ref('renderer/controls.ts','nudgeIfGated','function nudgeIfGated(')
    nudge=ref('tour/nudge.ts','nudge','function nudge(')
    cleanup=ref('tour/nudge.ts','untilAnimationEnds','function untilAnimationEnds(')
    reduce=ref('styles/driver.css','reduced shake','@media (prefers-reduced-motion: reduce)')
    refs=[config,transfer,midway,stage,shape,ease,fade,tip,font,copy,gate,nudge,cleanup,shake,flash,reduce,
          ref('core/engine.ts','driver.nudge','nudge: (message?'),ref('tour/highlight.ts','destroyHighlight','function destroyHighlight(')]
    describe(p,refs,[
      ('mask.color','#000','CSS','遮罩',config),('mask.opacity',.7,'ratio','遮罩透明度参数',config),
      ('stage.padding',10,'px','目标四边扩展',config),('stage.radius',5,'px','挖孔圆角上限',config),
      ('popover.offset',10,'px','浮层偏移',config),('popover.padding',15,'px','内容内距',tip),
      ('popover.radius',5,'px','卡片圆角',tip),('popover.minWidth',250,'px','最小宽度',tip),('popover.maxWidth',300,'px','最大宽度',tip),
      ('popover.bg','#fff','CSS','提示卡背景',tip),('popover.text','#2d2d2d','CSS','正文前景',tip),
      ('popover.title',19,'px','标题',font),('popover.body',14,'px','说明',copy),
      ('transfer.duration',400,'ms','切步默认时长',config),('nudge.amplitude',6,'px','受阻水平幅度',shake)],
      '分析：保留真实页面作为参照，遮罩负责压低无关内容，提示卡晚于聚焦框开始移动。核心是几何对齐和阅读先后。改换颜色时仍要能区分页面、洞口和说明。',
      '默认黑色遮罩不透明度 0.7，白色提示卡、深灰正文。所查基础样式没有成对的深浅色 Token。覆盖主题时检查洞口在暗色页面上的可辨性。',
      '字体变量默认从 Helvetica Neue、Inter、系统无衬线回退。标题 19px、700、行高 1.5。说明 14px。宿主导航的字体不会自动等于提示卡字体。',
      '目标 DOM 与引导层独立。全视口 SVG 遮罩 → 圆角洞口，提示层独立定位。过渡后重测活动元素。示例缩到局部工作面板，未重建跨层定位。\n\n目标边缘扩展 10px，圆角先限制为半宽或半高以内再向下取整。卡片宽度默认 250–300px，内距 15px。窄屏需按可用宽度限宽，避免挡住目标。',
      '遮罩用形状路径保留内部孔洞。主要层次靠明度和覆盖范围。受阻反馈可切换到 3px 外圈渐隐，避免为整页做实时模糊。',
      '关闭与导航操作由引导层负责。宿主目标图标大小不决定洞口半径。迁移建议保留可读按钮标签与键盘退出。',
      'core/context 提供默认配置。tour/highlight 管理事务和重新定位，overlay 负责 SVG 几何，renderer/controls 判断动作门槛，tour/nudge 处理提示生命周期。',
      '切步隐藏旧卡，首步和普通换步使用不同的显示时机。尚未完成且未处于等待中的动作步骤可触发提醒。过渡完成后再同步目标焦点。')
    component(p,'guided-spotlight','分步聚焦提示',refs,use='在真实界面中解释可操作目标',
      structure='宿主目标 + SVG 覆盖层 + 标题、说明、操作按钮组成的浮层',
      parameters='目标外扩 10px，最大圆角 5px，主过渡默认 400ms。',states='初次显示、换步、等待、受阻、结束。等待态部分文字与页脚透明度 0.55。焦点在换步提交后更新。目标控件悬停和按下由宿主决定。',
      api='driver({steps, animate, duration, stagePadding, stageRadius})，drive、moveNext、nudge、destroy。回调和矩形刷新须绑定到当前步骤。',
      behavior='移动开口并在中点更新说明。操作受阻只提醒，避免误推进。',migration='分离目标测量与浮层布局，换步时取消旧时钟。关闭后归还焦点。',
      example="const tour = driver({ steps: [{ element: '#save', popover: { title: '保存草稿' } }] })，待目标挂载后调用 tour.drive()。",
      avoid='目标 DOM 不稳定、不可聚焦、弹层与宿主争夺焦点的场景。',related=['driver-js.animation.stage-transfer','driver-js.animation.blocked-nudge'])
    animation(p,'stage-transfer','聚焦洞口移动与中途换卡','navigation',[transfer,midway,stage,shape,ease,config,fade],
      effect='开口从旧矩形靠向新目标，位置和宽高一起变化，后续步骤中途出现提示卡。',trigger='已开始的引导切换到另一个目标',
      start=dict(rect='上帧激活框，缺省取旧元素可见框',popover='隐藏旧卡'),end=dict(rect='当前目标可见框',focus='提交后同步'),
      timing=dict(duration_ms=400,easing='easeInOutQuad',popover_fraction=.5,css_popover_fade_ms=400),
      properties=dict(padding_px=10,radius_px=5,opacity=.7,coordinates=['x','y','width','height']),
      sequence=['隐藏旧提示','按当前矩形和目标逐帧插值','非首步的动画换步在半程渲染新提示','400ms 默认时钟结束后提交目标，卡片淡入独立结束'],
      mechanism='t 为归一时间，前半权重 2t²，后半 1−2(1−t)²。每个分量更新为当前值加权重乘剩余距离。源码重复读取上次结果和目标矩形，不能简单替换为固定起点 tween。渲染时才应用外扩和半径限制。分析：可以追踪变化中的目标，轨迹也受刷新率影响。',
      interrupt='每帧检查 ownsTransition。结束后再核对所有权并补做错过的刷新。重定向应沿用当前显示框，取消旧步骤回调。',
      accessibility='animate 可禁用切步。示例响应减少动态，直接提交目标并显示说明。',performance='每帧读取目标几何并更新 SVG。复杂宿主先批量读再写，避免同步布局。应测试滚动容器、窗口变化和高刷新率下的轨迹。',
      use='真实页面的逐步说明',avoid='固定速度镜头跟随或不稳定的虚拟化目标')
    animation(p,'blocked-nudge','受阻轻摇与静态位置闪边','feedback',[gate,nudge,cleanup,shake,flash,reduce],
      effect='提示卡左右振幅逐次减半，减少动态时保持位置，仅外圈褪色。',trigger='动作步骤尚未完成且没有等待，或对可见提示主动 nudge',
      start=dict(x_px=0),end=dict(x_px=0,cleanup='移除提醒类'),
      timing=dict(duration_ms=500,easing='ease-in-out',reduced_easing='ease-out'),properties=dict(distance_px=6,ring_px=3,ring_color='#f59e0b',cleanup_extra_ms=150),
      sequence=[dict(percent=i*20,x_px=x) for i,x in enumerate([0,-6,6,-3,3,0])],
      mechanism='每段按 CSS ease-in-out 过渡。前后各一次全幅、半幅摆动后归零。减少动态分支用等时长外圈从橙色到透明。分析：保留反馈同时不改变当前步骤。',
      interrupt='检查 wrapper 挂载与显示状态。移除类、读 offsetWidth 后重新加类。只接受提醒动画结束事件，并用时长加 150ms 的计时器兜底。示例用 Web Animations 取消后重启。',
      accessibility='位置不动的闪边仍有变化，另用文字说明未满足的操作条件。示例增加状态读数。',performance='原库为重启做一次同步布局读取，连续按键要防止重复抖动。阴影动画有重绘开销，范围限制在卡片。',use='引导步骤被拦截',avoid='正常成功反馈或高频输入校验')

def notation():
    p=create('rough-stuff/rough-notation','668ba82ac89c903d6f59c9351b9b85855da9882c','2020-10-29T18:30:31-07:00',14,
        'Rough Notation','0.5.1','Copyright (c) 2020 Preet Shihn',['TypeScript','SVG','Rough.js','CSS Animations'],
        '用手绘笔迹强调网页中的内容。按真实文本行宽和笔画长度分配时间，支持多目标顺序标注。',
        dict(ui=['src/rough-notation.ts'],motion=['src/render.ts','src/keyframes.ts'],theme=['src/model.ts','src/render.ts']),
        'master',license_file='LICENSE',analysis_date=DAY)
    p['extra_patterns']['svg-stroke']=r'getClientRects|getTotalLength|[sS]troke[Dd]ash|stroke-dash|animationD|_animationDelay|durationOffset|[rR]enderAnnotation|[iI]terations|[aA]nnotationGroup|[aA]nimate\b|[aA]nimation\b|[rR]oughness'
    def api(sym,key):return source(p,'src/rough-notation.ts',sym,key)
    def render(sym,key):return source(p,'src/render.ts',sym,key)
    duration=source(p,'src/model.ts','DEFAULT_ANIMATION_DURATION')
    options=render('getOptions','function getOptions(');defaults=render('renderAnnotation','export function renderAnnotation')
    padding=render('parsePadding','return [5, 5, 5, 5]');line=render('underline',"case 'underline'")
    mark=render('highlight',"case 'highlight'");length=render('path measurement','const length = path.getTotalLength()')
    ink=render('stroke',"config.color || 'currentColor'");dash=render('durationOffset','let durationOffset =')
    frames=source(p,'src/keyframes.ts','ensureKeyframes')
    setup=api('attach','const prepend =');observer=api('attachListeners','private attachListeners()')
    show=api('show','show(): void');hide=api('hide','hide(): void');remove=api('remove','remove(): void')
    lines=api('render','const totalDuration =');rects=api('rects','private rects()')
    group=api('annotationGroup','export function annotationGroup(')
    refs=[duration,options,defaults,padding,line,mark,length,ink,dash,frames,setup,observer,show,hide,remove,lines,rects,group]
    describe(p,refs,[
      ('annotation.duration',800,'ms','每个标注默认总时长',duration),('annotation.padding',5,'px','默认四边留量',padding),
      ('stroke.width',2,'px','常规线宽回退',defaults),('stroke.color','currentColor','CSS','未传颜色时',ink),
      ('stroke.iterations',2,'passes','默认重复笔数',defaults),('stroke.roughness',1.5,'coefficient','普通笔触',options),
      ('highlight.roughness',3,'coefficient','高亮笔触',options),('highlight.width',.95,'rect height','高亮相对行框高度',mark),
      ('stroke.easing','ease-out','CSS','每条路径的独立缓动',dash)],
      '分析：保留原文阅读位置，用往返的细线或背景色带吸引视线。标注只提供视觉强调，关键含义要保留在文字里。笔迹的随机起伏和时间分配相互独立。',
      '颜色默认 currentColor，由 SVG 继承上下文。高亮建议显式指定与正文对比充分的色带。上游未规定固定亮暗主题。',
      '沿用被标注的字体、行高和字号。高亮笔宽取行框高度的 95%。字库切换和缩放后应检查断行。',
      'SVG 绝对定位且允许溢出，pointer-events 为 none。高亮置于目标前面并把静态定位的目标改为 relative，其余标注放在目标后。\n\n普通模式用整体外接矩形，multiline 用 getClientRects()。默认 padding 为四边 5px，下划线取底边加底部留量。可传数字或各边数组。',
      '路径无填充，用笔触覆盖。Rough.js 负责几何扰动。线条与色带的粗糙度参数不同。避免祖先 overflow 裁掉外侧描边。',
      '不依赖图标，视觉单元为线段、封闭形状和括号。迁移时避免把手绘标注做成可点击按钮。',
      'RoughAnnotationImpl 管理挂载和测量，renderAnnotation 把几何操作转成路径，ensureKeyframes 注入描边动画。annotationGroup 给每个对象设置累计延迟。',
      '初次 show 绘制，已展示时再 show 会清理后无动画重绘。hide 清空路径，remove 同时移除 SVG 和监听。resize 与 ResizeObserver 协助重测。')
    component(p,'inline-markup','行内手绘标注',refs,use='多行阅读、教程和重点提示',
      structure='原始文本 + 相邻 SVG → 每行多条 path。组合调用持有多个标注对象。',
      parameters='每目标默认 800ms，普通线宽 2px、底部留量 5px、默认两笔。',states='未挂载、隐藏、显示。SVG 透传指针，未提供悬停、按下、禁用或焦点样式。重播需先 hide。',
      api='annotate(element, config) 返回 show、hide、remove 等方法。annotationGroup 接收有序对象数组。',
      behavior='按 DOM 行框拆分总时间，再按每个路径长度比例分配局部时间。',migration='在稳定布局后测量，用单一坐标空间保存行框。把视觉标记和语义强调分开。',
      example="const a = annotate(el, { type: 'underline', multiline: true })，调用 a.show()，卸载时调用 a.remove()。",
      avoid='高频编辑文本、无限增长列表和依靠颜色传达唯一信息的界面。',related=['rough-notation.animation.'+k for k in ('return-stroke','line-highlight','group-sequence')])
    a11y='原配置支持 animate:false，未见跟随系统减少动态的判断。示例在该偏好下直接显示最终路径。'
    for key,title,ref,style,prop,effect,method,use,avoid in [
      ('return-stroke','双向回笔下划线',line,'underline',dict(stroke_px=2,padding_bottom_px=5),
       '沿文字底边画出一笔，第二笔从另一端折返，形成轻微的不重合。',
       'y=行框底边+底部留量。按笔次奇偶切换左右方向，rtl 改变首笔。每笔的虚线长度和初始偏移为实际路径长度，偏移最终归零。分析：每笔独立减速使折返点清楚。',
       '短标题、单个关键词','行距过窄或容易与链接混淆的文本'),
      ('line-highlight','多行荧光笔分段扫过',mark,'highlight',dict(height_factor=.95,roughness=3),
       '色带在原文下方沿每行中线依次扫过，折行后短行用时更短。',
       '开启 multiline 后，行 i 获得 D×wᵢ/Σw。行内路径 j 再获得该行时间的 Lⱼ/ΣL。每笔独立 ease-out。高亮使用行框中心和 0.95 倍框高。分析：按宽度分摊可避免短尾行停留过久。',
       '响应式段落中的多行短句','频繁实时换行或零宽隐藏目标')]:
        animation(p,key,title,'emphasis',[ref,duration,defaults,padding,options,rects,lines,length,dash,frames,show,observer],
          effect=effect,trigger='首次 show 或 hide 后重新 show',start=dict(dash_offset='L'),end=dict(dash_offset=0),
          timing=dict(duration_ms=800,easing='ease-out',delay_ms='组偏移 + 之前行与笔画的已分配时长'),
          properties=dict(kind=style,passes=2,**prop),sequence=['量取矩形','行宽分摊','测路径长度','各笔按累计偏移依次绘制'],
          mechanism=method,interrupt='显示中重复 show 走无动画重绘。hide 清空旧路径。尺寸改变后须重测。示例让显式按钮从头重播。',
          accessibility=a11y,performance='测量文本和 getTotalLength 需要浏览器几何信息。批量读取，避免逐帧重新建线。大量 SVG 描边动画可能增加绘制成本。',use=use,avoid=avoid)
    animation(p,'group-sequence','多目标标注顺序接力','sequence',[group,duration,lines,dash,show,hide,remove],
      effect='首个标注完成后，下一处才开始绘制。示例先画下划线，再扫过多行重点。',
      trigger='annotationGroup([...]).show()',start=dict(delay_ms=0),end=dict(duration='各项时长之和，正常非零配置'),
      timing=dict(duration_ms=None,default_item_ms=800,easing='各路径 ease-out',delay_ms='前序项目配置时长之和'),
      properties=dict(default_pair_ms=1600,group_delay='prefix sum'),
      sequence=['建组时写入累计偏移','调用所有 show','各自 CSS 延迟控制开笔'],
      mechanism='组方法同步启动全部子项，并未逐个等待完成事件。两项都按默认时长时，第二项偏移 800ms。注意 animationDuration=0 在组计算中贡献零，而单项 render 使用 || 回退到默认时长，可能出现重叠。禁用动画宜用 animate:false。',
      interrupt='成员对象保存组偏移，重新分组会重写。组 hide 清除各自路径。宿主负责 remove 与解绑。',accessibility=a11y,
      performance='组启动时就会生成全部路径，延后显示不等于延后分配。超长文档按可见段落分组。',use='有限步骤的阅读节奏',avoid='依赖上一步异步数据成功才允许开始的流程')
