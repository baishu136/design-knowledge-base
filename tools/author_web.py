"""Focused studies of three Web libraries. All samples are independent."""
import json, re
from build import project, animation, component, doc, token, source, dump, text_file

DATE='2026-12-27'
def create(repo,sha,date,count,title,version,owner,stack,description,paths,branch='main',*,license_file='LICENSE.md',version_file='package.json',analysis_date=DATE,project_id=None):
    pid=project_id or repo.split('/')[1]
    root='source-repositories/'+repo.split('/')[1]
    url='https://github.com/'+repo
    p=project(pid,root,url,sha,version,['Web'],stack,description,paths)
    if pid=='auto-animate':license_file='LICENSE'
    if pid=='number-flow':version_file='packages/number-flow/package.json'
    assert json.loads(text_file(p['root'],version_file))['version']==version
    assert owner in text_file(p['root'],license_file)
    notes=f'按默认分支取浅克隆并运行 git fsck --full，固定 {count} 个 Git blob。未安装依赖或执行上游项目。'
    p.update(license='MIT',analysis_date=analysis_date,license_file=license_file,omit_source_text=True,
        legal=f'{owner}。根目录 {license_file} 采用 MIT。复制或分发原实现的重要部分须保留版权与许可全文。未打包上游依赖、演示媒体和品牌资产。示例为独立 Web 重写。',
        metadata=dict(name=title,branch=branch,version_source=version_file,priority_modules=paths['ui']),
        initial_review=dict(branch=branch,commit=sha,commit_date=date,verified_blobs=count,notes=notes),
        scan_extensions=['.ts','.tsx','.vue','.svelte','.js','.jsx','.mjs','.css','.html','.md','.mdx'],
        extra_patterns={'web-motion':r'\.animate\(|KeyframeEffect|MutationObserver|requestAnimationFrame|transform:|[sS]wipe|[tT]iming|[pP]resence|[sS]pin|[tT]rend|opacity:|getBoundingClientRect'},
        animation_footer='独立 HTML 覆盖本条关键轨道，参数差异见示例说明。')
    dump('projects/'+pid+'/references/acquisition.json',dict(repository=url,commit=sha,commit_date=date,branch=branch,project=pid,license='MIT',date=analysis_date,notes=notes))
    return p

def describe(p,refs,values,overview,colors,typography,layout,material,icons,architecture,interactions):
    for n,v,u,usage,ref,*theme in values:token(p,n,v,u,usage,ref,*theme)
    for name,body in [('overview',overview),('colors',colors),('typography',typography),('spacing',layout),('layout',layout),
                      ('materials',material),('icons',icons)]:
        if name=='spacing':body=layout.split('\n\n')[-1]+'\n\n[参数表](tokens.json)'
        elif name=='layout':body=layout.split('\n\n')[0]+'\n\n[尺寸与留白](spacing.md)'
        doc(p,'design-language/'+name+'.md',body,refs)
    doc(p,'architecture/overview.md',architecture,refs)
    doc(p,'interactions/overview.md',interactions,refs)

def motion(p,key,title,category,refs,timing,props,start,end,trigger,effect,method,interrupt,a11y,perf,use,avoid,gesture=None):
    animation(p,key,title,category,refs,effect=effect,trigger=trigger,start=start,end=end,timing=timing,properties=props,
              mechanism=method,interrupt=interrupt,accessibility=a11y,performance=perf,use=use,avoid=avoid,gesture=gesture)

def sonner():
    p=create('emilkowalski/sonner','0d32cb4cdab9bba16d373bd2b73450c1ae4a321b','2026-12-21T15:51:35+01:00',33,
        'Sonner','2.0.8','Copyright (c) 2023 Emil Kowalski',['React','TypeScript','CSS','Pointer Events'],
        'React 通知库，前景卡片保留完整消息，后排露出层数。悬停展开后可以逐条处理。',
        dict(ui=['src/index.tsx'],motion=['src/index.tsx','src/styles.css'],theme=['src/styles.css']))
    def ts(sym,key):return source(p,'src/index.tsx',sym,key)
    def css(sym,key):return source(p,'src/styles.css',sym,key)
    root=ts('Toaster','const Toaster =');toast=ts('Toast','const Toast =')
    config=ts('Toaster defaults','const VISIBLE_TOASTS_AMOUNT');measure=ts('Toast.offset','const offset = offsetBeforeRemove')
    pointer=ts('Toast.onPointerUp','const velocity =');drag=ts('Toast.onPointerMove','const getDampening =')
    shell=css('styled toast','padding: 16px');pile=css('collapsed transform','--scale: var(--toasts-before)')
    leave=css('swipe-out-right','@keyframes swipe-out-right');theme=css('light','--normal-bg: #fff')
    dark=css('dark','--normal-bg: #000');reduce=css('reduced','@media (prefers-reduced-motion)')
    refs=[root,toast,config,measure,shell,pile,theme,dark,reduce,css('mobile','max-width: 600px'),css('icon','width: 16px'),ts('hotkey',"hotkey = ['altKey'")]
    describe(p,refs,[
      ('toast.width',356,'px','默认宽度',config),('stack.gap',14,'px','堆叠和展开间距',config),('stack.visible',3,'count','可见数',config),
      ('toast.padding',16,'px','内边距',shell),('title.size',13,'px','基础字号',shell),('toast.radius',8,'px','默认圆角',css('radius','--border-radius: 8px')),
      ('toast.surface','#fff','CSS','普通背景',theme,'light'),('toast.surface','#000','CSS','普通背景',dark,'dark'),
      ('toast.shadow','0px 4px 12px rgba(0, 0, 0, 0.1)','CSS','卡片投影',shell),('lifetime',4000,'ms','普通通知默认存留',config),
      ('swipe.distance',45,'px','释放阈值',config),('swipe.speed',.11,'px/ms','速度阈值',pointer)],
      '分析：后排把文字淡到不可见，只让轮廓提示排队数量。移植应保留前景优先级、展开时的可读间隙和离场前的位置快照。颜色可以替换。',
      '浅色普通卡为白底、gray4 边、gray12 字。深色切为黑底、20% 亮度灰边、gray1 字。普通与 richColors 状态分开处理。',
      '系统无衬线栈。默认 13px，标题 500 / 1.5，说明 400 / 1.4。多行消息测量实际高度。',
      'Toaster → 按位置分组的列表 → Toast → 图标、标题、说明、操作。底部向上展开，顶部反向。屏宽不超过 600px 时使用移动端偏移。\n\n桌面边距默认 24px，移动端 16px。宽 356px，内边距 16px，组间隙 14px。测量前序高度之和避免长说明挤压下一条。',
      '默认 1px 实线、8px 圆角，阴影 0 4px 12px 黑色 10%。展开依靠层级、位移和透明度。','图标槽 16px 方形且不压缩。业务符号与动作区分开。',
      '入口 src/index.tsx 维护位置分组、可见窗口与焦点。每条 Toast 负责测量、剩余计时、指针和退出。样式读取 data 属性与 CSS 变量。','Alt+T 可将焦点移到通知。悬停、交互等状态暂停剩余倒计时。loading 和无限时长不按普通倒计时关闭。')
    component(p,'toast-stack','可展开通知栈',refs+[pointer,drag],use='多条非阻塞反馈',structure='Toaster → 列表 → Toast → 内容与操作',
      parameters='默认三层、356px、间隔 14px，4000ms 普通寿命。',states='前景可操作，后层收起时隐藏内容。悬停或聚焦展开，按下锁轴。不可关闭时禁用滑走，无选中态。',
      api='position、visibleToasts、gap、duration、swipeDirections。关闭回调 onDismiss，超时 onAutoClose。',behavior='按真实内容高度堆叠，删除前冻结偏移，退出后移除。',
      migration='按稳定 ID 保存高度和剩余时间。示例固定三条、无限时长、右下方向，提供键盘替代。',example='放置 <Toaster position="bottom-right" /> 后调用 toast("已保存")。',avoid='强制确认、不可丢失的错误详情。',related=['sonner.animation.stack-unfold','sonner.animation.swipe-dismiss'])
    a11y='CSS 在 prefers-reduced-motion 下关闭过渡及动画，保留键盘操作。'
    motion(p,'stack-unfold','异高通知堆叠展开','layout',[measure,pile,toast,root,config,shell,reduce],
      dict(duration_ms=400,easing='CSS ease（未覆写的 transition timing）'),dict(gap_px=14,scale_step=.05,visible=3),
      dict(scale='1−0.05i',bottom_shift_px='−14i',height='首条高度'),dict(scale=1,height='自身高度',offset='前序高度之和 + i × gap'),
      '悬停、聚焦或默认展开','露边卡片逐层拉开并显出内容。',
      'i 从 0 开始。底部堆叠沿负 Y 移动。注意 --scale 展开后 calc(-1 * i * 0.05 + 1) 的加法优先级。展开同时切换高度、内容透明度与偏移。分析：差异高度适合按前缀和定位。',
      '移除时先记当前 offset，余下各项重排。快速反转交由 CSS 过渡从中间值续接。',a11y,
      '测量会强制布局，height 插值也有布局成本。可按位置缓存高度，内容真正改变时才更新。','通知中心预览','大量常驻行')
    motion(p,'swipe-dismiss','方向约束与速度滑走','gesture',[pointer,drag,leave,config,reduce],
      dict(duration_ms=200,easing='ease-out'),dict(distance_px=45,velocity_px_ms=.11,lock_px=1,resistance_divisor=20,unmount_ms=200),
      dict(offset='松手位移',alpha=1),dict(offset='沿允许方向再走自身一个宽或高',alpha=0),
      '松手且方向合法，距离 ≥45px 或平均速度 >0.11px/ms','正向跟手，逆向阻尼，释放时快速滑出或回位。',
      '任一轴超过 1px 后按较大分量锁轴。禁用方向的位移 d/(1.5+|d|/20)。计算 |实际位移|/按下至释放毫秒，方向检查优先。成功后关键帧从已有位移开始，透明度同步归零。',
      '未达标时清空位移和锁轴，恢复普通过渡。退出成功触发删除与 onDismiss，延迟卸载。',a11y,
      '拖动期关闭 transition，更新 CSS 变量。避免在每个 move 读取全列表几何。','可撤销的弱提示','滑动直接删除业务数据','文本被选中时停止拖动。示例取消指针会复位。')

def number():
    p=create('barvian/number-flow','41c1be83b2180b28a4e56c42a8fea37f4cdaad63','2026-12-26T07:53:28-08:00',418,
        'Number Flow','0.6.2','Copyright (c) 2024 Maxwell Barvian',['TypeScript','Web Components','Web Animations API','Intl.NumberFormat'],
        '分位滚动的数字显示组件，分别处理字形、符号和宽度。适合价格与统计读数。',dict(ui=['packages/number-flow/src/'],motion=['packages/number-flow/src/lite.ts','packages/number-flow/src/plugins/'],theme=['packages/number-flow/src/styles.ts']))
    base='packages/number-flow/src/'
    def ref(name,s,key):return source(p,base+name+'.ts',s,key)
    opts=ref('lite','NumberFlowLite.defaultProps','transformTiming: {')
    check=ref('lite','computedAnimated','this.respectMotionPreference ||')
    digit=ref('lite','Digit.getDelta','getDelta() {')
    spin=ref('lite','Digit','export class Digit')
    width=ref('lite','Num.didUpdate','const dWidth =')
    alpha=ref('lite','AnimatePresence','class AnimatePresence')
    continuous=ref('plugins/continuous','getDelta','getDelta(value')
    mask=ref('styles','halfMaskHeight','export const halfMaskHeight')
    scale=ref('styles','--scale-x','--scale-x: calc(')
    fmt=ref('index','NumberFlow','export default class NumberFlow')
    refs=[fmt,opts,check,spin,digit,width,alpha,continuous,mask,scale]
    curve=text_file(p['root'],base+'lite.ts').split('easing: `')[1].split('`')[0]
    describe(p,refs,[('transform.duration',900,'ms','横移与未覆写的滚动',opts),('transform.easing',curve,'CSS','完整采样曲线',opts),
      ('opacity.duration',450,'ms','增删符号',opts),('opacity.easing','ease-out','CSS','显隐',opts),('digit.max',9,'integer','默认最高字形',spin),
      ('mask.height',.25,'em','上下柔边默认值',mask),('mask.width',.5,'em','两侧遮罩留白',mask),
      ('line.height',1,'ratio','宿主行盒',ref('styles','line-height','line-height: 1;'))],
      '分析：读数变化时让未变化的位保持稳定。位权比字符串下标更可靠，例如加入千分位不会把个位错认成十位。连续插件适合强调数值跨度。',
      '以宿主文字色和背景为准。遮罩里的黑色表示不透明区域，不应提取为主题黑。深浅色需在目标界面验证。',
      '行高 1。数字逐位分解，样式以 em 跟随字体。分析：先确定字体和区域格式，再测量宽度。示例使用等宽数字，原组件未限定示例字体。',
      'NumberFlow → 前缀、Num、后缀。Num 分整数与小数 Section，内部以 Digit 和符号组成。数值区根据实测宽度适配，未见固定屏幕断点。\n\n上下遮罩默认 0.25em，半高按像素取整，水平留出 0.5em。外层缩放后要反算遮罩宽度。',
      'CSS 多层遮罩平滑裁切滚动中的字符，内部反向缩放抵消拉伸。宿主提供卡片材质。','货币与百分号属于格式化片段。上游没有为该读数规定独立图标尺寸。',
      'index.ts 处理格式与入口。lite.ts 执行更新前测量、修改分段、更新后测量和 WAAPI。styles.ts 注册 CSS 变量，continuous.ts 根据位权介入增量。','输入变化先判断方向、可见性与减动偏好。可访问名称使用格式化整值，避免朗读滚动中的中间字形。')
    component(p,'number-display','分位数字读数',refs,use='金额、余额、累计量',structure='前缀 → 整数与小数 → 后缀，单独保留分隔符',
      parameters='默认十进制，900ms 位移与 450ms 透明度。字体颜色跟随宿主。',states='首次建立静态值，后续按趋势滚动；动画可禁用。作为只读输出无悬停、按压、选中或焦点行为。',
      api='value、format、locales、trend、digits、plugins、animated。以最终字符串作为可访问输出。',behavior='数字位置按位权复用。新增或消失的位另做透明度过渡。',
      migration='以个位和小数点为锚，符号独立处理。示例限定非负整数。',example='注册组件后给 number-flow 元素的 value 依次赋 999 和 1000。',avoid='逐帧更新的原始遥测数据，或需要复制完整精度的编辑器。',related=['number-flow.animation.digit-carry','number-flow.animation.width-reflow'])
    a11y='默认 respectMotionPreference 开启。动画能力、可见性、文档状态任一不满足时走静态路径。'
    motion(p,'digit-carry','趋势进位与低位整圈滚动','numeric',[spin,digit,continuous,opts,check],dict(duration_ms=900,easing=curve,override='spinTiming ?? transformTiming'),
      dict(max_digit=9,continuous='可选插件',delta='由符号与位权决定'),dict(delta='−本位有向差'),dict(delta=0),
      '更新数值且动画可用','个位从 9 到 0 可只前进一格。启用连续插件时，变化位以下未变的数字也能转一圈。',
      '默认趋势为总差的符号。本位差与趋势相反时按方向加减一圈，圈长为 max+1。连续插件先找最高变化位，低位同值则覆盖为圈长乘趋势。分析：位权一致时可避免逆向跳字。移植时用整数行高表达增量，按列裁切。',
      '原实现用 accumulate 叠加自定义变量，动画结束移除 is-spinning。示例重建轨道，不保留快速改值时的亚像素进度。',a11y,
      '每位含多个候选字形，成本随位数和显示数量增加。合并同帧更新，避免在滚动帧重新格式化。','计数器、区间变化','把整圈误解为真实逐整数遍历')
    motion(p,'width-reflow','跨千位的宽度补偿与符号交接','layout',[width,alpha,scale,mask,opts,check],
      dict(duration_ms=dict(transform=900,opacity=450),easing=dict(transform=curve,opacity='ease-out')),dict(mask_width_em=.5,opacity_in_delta=-.9999),
      dict(dx='旧左边−新左边',dWidth='旧宽−新宽'),dict(dx=0,dWidth=0),
      '格式化后的数字宽度或符号发生变化','数值区横向扩展，已有字形保持比例，新增分隔符淡入。',
      '外层按 1+dWidth/width 缩放，内部以倒数补偿，dx 归零。透明度在另一条较短轨道上累加。分析：用像素宽差而非固定倍率便于中断。浏览器示例逐列测量水平差，独立淡入新符号。',
      '先测量再发起动画。原组件独立跟踪字符在场状态，快速折返需避免旧字形结束事件移除新值。',a11y,
      '边界读取可能强制同步布局。批处理多组数字的读写，避免给整页字符都常驻 will-change。','千分位与前后缀变化','无确定宽度或尚未加载字体的隐藏节点')

def auto():
    p=create('formkit/auto-animate','cdaef5660220f562770f84fec6733a13b97438e8','2026-11-24T01:07:22-05:00',240,
        'AutoAnimate','0.11.0','Copyright 2022 FormKit Inc.',['TypeScript','MutationObserver','ResizeObserver','Web Animations API'],
        '监听父容器及直接子项的布局变化，自动选择移位、新增与删除轨道。适合动态表单和短列表。',
        dict(ui=['src/index.ts'],motion=['src/index.ts'],theme=[]),'master')
    def fn(name):return source(p,'src/index.ts',name,'function '+name+'(')
    root=fn('autoAnimate');remain=fn('remain');add=fn('add');remove=fn('remove')
    opts=source(p,'src/index.ts','options','duration: 250')
    refs=[root,opts,remain,add,remove,fn('getTransitionSizes'),fn('animate'),fn('cleanUp'),fn('preserveRowLayout')]
    describe(p,refs,[('layout.duration',250,'ms','保留与移除的基础时间',opts),('layout.easing','ease-in-out','CSS','保留项',opts),
        ('insert.multiplier',1.5,'ratio','进入时长倍率',add),('insert.hold',.5,'offset','透明关键帧',add),('insert.scale',.98,'ratio','入场初始',add),
        ('insert.easing','ease-in','CSS','插入',add),('remove.scale',.98,'ratio','退出终点',remove),('remove.easing','ease-out','CSS','移除',remove),
        ('remove.z',100,'z-index','脱流节点',remove),('remove.margin',0,'CSS','防止重复留白',remove)],
        '分析：这个库的辨识度来自结构变化的连续性。已有节点先到新位置，新增内容延后显现，旧节点在原位淡出。移植时保留身份与测量顺序。',
        '核心无主题调色板。保留业务颜色及深浅主题，透明度轨道只改变在场感。','沿用宿主字号和行高。换行改变尺寸，需在字体可用后测试。示例文字不是框架 Token。',
        '父容器 → 直接子项。MutationObserver 关注 childList，ResizeObserver 辅助更新测量。静态定位的父项可被改为 relative。没有固定导航或断点。\n\n间距由宿主提供。比较旧新边界时处理盒模型。移除后固定原尺寸和坐标、清除 margin。表格另保留单元格宽度。',
        '默认只使用位移、尺寸、缩放与透明度。退出态 absolute、z-index 100、禁用指针事件。','图标由业务提供。列表操作应保持可访问名称，不依赖图标动画表达状态。',
        'autoAnimate 建立观察与控制器。animate 根据连接状态及坐标缓存分派 remain、add、remove。销毁时停止观察和计时。','父级接收配置或插件，子项无需持有运动状态。保留稳定 key，避免一次排序全部卸载。插件路径可自行接管样式与时序。')
    component(p,'animated-list','自动让位列表容器',refs,use='过滤、排序、插入和删除',structure='定位父项及稳定身份的直接子项',
      parameters='默认基础时间 250ms，入场 1.5 倍，退出层级 100。尺寸由宿主测量。',states='已有、进入、离场、禁用。悬停、按下、焦点和选中由宿主实现。退出项不接收指针。',
      api='autoAnimate(parent, options) 返回控制器，可 enable、disable 和 destroy。输出为 DOM 排布与动画。',behavior='比较旧坐标和新布局，保留节点补位，离场节点临时脱流。',
      migration='将数据变更、测量与播放分离。键盘删除前把焦点移回稳定控件。',example='const controller = autoAnimate(list)；卸载时调用 controller.destroy()。',avoid='节点循环复用的虚拟长列表、位置由另一套 transform 引擎拥有的元素。',
      related=['auto-animate.animation.'+k for k in ('retain-position','delayed-add','pinned-remove')])
    a11y='初始化检查 prefers-reduced-motion。默认配置尊重偏好，插件或显式覆盖需单独处理。'
    motion(p,'retain-position','重排位移与锚边修正','layout',[remain,opts,fn('getTransitionSizes'),fn('animate'),root],dict(duration_ms=250,easing='ease-in-out'),
      dict(delta='old−new',skip_axis='右边或底边未变'),dict(translate='旧位置减新位置',size='旧尺寸'),dict(translate=0,size='新尺寸'),
      '已测量的子项在新布局中仍存在','先提交新顺序，再让留存项从旧位置补到新位置。',
      '测量两次边界，按旧减新反向平移。若右边或下边不变，对应轴归零。仅尺寸变化时附带 width 或 height。分析：固定边可避免反向偏移和尺寸变换重复补偿。',
      '重新分派前取消现有动画。迁移时先读取当前视觉矩形，再批量写入终态。',a11y,'几何读取与尺寸插值可能造成重排。分开读写，纯换序只做 transform。','可排序列表','帧内反复测量全页')
    motion(p,'delayed-add','先让位再显现','presence',[add,opts,root],dict(duration_ms=375,easing='ease-in',formula='250 × 1.5，默认配置推导'),
      dict(duration_factor=1.5,hold_offset=.5,scale=.98),dict(scale=.98,opacity=0),dict(scale=1,opacity=1),
      '观察到真正新增的节点','新行先占位，旧行让开后才浮现。',
      '关键帧偏移 0 和 0.5 都保持 scale .98、透明度 0，末帧恢复。全局 ease-in 影响采样，因此 0.5 不能直接写成固定毫秒延迟。分析：减少文字交叠。',
      '若插入后立即删除，旧轨道需交还给删除分支。示例从当前可见状态重定向。',a11y,'先布局再播放，透明阶段仍在文档流。批量插入时限制并发节点。','插入可见清单','必须瞬时可读的报警')
    motion(p,'pinned-remove','原位退出与邻项补位','presence',[remove,opts,fn('cleanUp'),fn('preserveRowLayout'),root],
      dict(duration_ms=250,easing='ease-out'),dict(scale=.98,z_index=100,origin='center'),dict(scale=1,opacity=1),dict(scale=.98,opacity=0,attached=False),
      '删除已知子项','旧内容固定在原位置逐渐消失，后排同时上移。',
      '重建离场位置后锁定宽高、绝对定位并禁用命中。删除与邻项布局并行。表格行额外冻结单元格。分析：固定旧位置可防止父项塌缩时文字被拖走。',
      'finish 或禁用时清理临时样式和占位。独立演示使用 inert 副本并在取消与结束时回收。',a11y,'脱流层短时增加绘制成本。避免复制带 ID、活动媒体或昂贵状态的子树。','删除记录或标签','复杂合并单元格需另行验证')

def build_web():
    sonner()
    number()
    auto()
