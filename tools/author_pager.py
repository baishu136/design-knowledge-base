"""FSPagerView source study. No vendor code or resources embedded."""
from build import project, animation, component, source, text_file, dump
from author_web import describe

def build_pager():
    pid='fs-pager-view'
    url='https://github.com/WenchaoD/FSPagerView'
    sha='f90ab7d2ee6847823708a0a4e11e87c3ee4e6e48'
    date='2025-01-02T11:38:18+08:00'
    day='2026-12-29'
    desc='iOS 图片分页与只读页码。以可见项中心相对视口的位置驱动九种变换，拖动时可回退到任意中间姿态。'
    tf='Sources/FSPageViewTransformer.swift'
    ly='Sources/FSPageViewLayout.swift'
    pv='Sources/FSPagerView.swift'
    ce='Sources/FSPagerViewCell.swift'
    pc='Sources/FSPageControl.swift'
    ex='FSPageViewExample-Swift/FSPagerViewExample/'
    paths=dict(ui=[pv,ce,pc],motion=[ly,tf],theme=[ce,pc])
    p=project(pid,'source-repositories/FSPagerView',url,sha,'0.8.3',['iOS'],['Swift','UIKit','UICollectionView','Core Animation'],desc,paths)
    owner='Copyright (c) 2017 FSPagerView (https://github.com/WenchaoD/FSPagerView)'
    assert owner in text_file(p['root'],'LICENSE')
    notes='master 浅克隆，git fsck --full 通过，83 个 blob。静态检查 Swift 与示例，未执行上游脚本或构建原生目标。'
    p.update(license='MIT',analysis_date=day,omit_source_text=True,
        legal=owner+'。分发源码或实质部分时随附根 LICENSE 的完整 MIT 许可和版权声明，保留文件署名。演示采用独立绘制的 SVG，未使用上游照片、商标或源码。',
        metadata=dict(name='FSPagerView',branch='master',version_source='FSPagerView.podspec',priority_modules=[tf,ly,pc]),
        initial_review=dict(branch='master',commit=sha,commit_date=date,verified_blobs=83,notes=notes),
        scan_extensions=['.swift','.plist','.podspec','.md','.storyboard','.h','.m'],
        extra_patterns={'collection-motion':r'CATransform|CATransaction|[Tt]ransform|[Dd]ragging|[Ss]croll|[Vv]elocity|[Tt]imer|[Aa]nimate|[Rr]otate|[Ii]nvalidateLayout'},
        animation_footer='与分页组件共用独立横向 HTML。用下拉菜单选择变换，用进度尺检查中间帧。未在 UIKit 验证。')
    dump('projects/'+pid+'/references/acquisition.json',dict(repository=url,commit=sha,commit_date=date,branch='master',project=pid,license='MIT',date=day,notes=notes))
    def ref(path,s,n=None):return source(p,path,s,n)
    pod=ref('FSPagerView.podspec','podspec','0.8.3')
    spm=ref('Package.swift','SwiftPM','.iOS(.v12)')
    ruler=ref(ly,'applyTransform','attributes.position = (attributes.center.x')
    prep=ref(ly,'prepare','override open func prepare')
    snap=ref(ly,'targetContentOffset','if abs(velocity.x)')
    invalid=ref(ly,'shouldInvalidateLayout')
    slide=ref(pv,'automaticSlidingInterval','open var automaticSlidingInterval')
    gap=ref(pv,'interitemSpacing','open var interitemSpacing')
    dist=ref(pv,'decelerationDistance','open var decelerationDistance')
    timer=ref(pv,'scrollViewWillBeginDragging')
    size=ref(ex+'TransformerExampleViewController.swift','transformer sizes','case .crossFading, .zoomOut')
    title=ref(ce,'textLabel','textLabel.font =')
    band=ref(ce,'text background','UIColor.black.withAlphaComponent')
    pad=ref(ce,'layoutSubviews','textLabel.font.pointSize*1.5')
    shadow=ref(ce,'contentView.layer.shadow','self.contentView.layer.shadowColor')
    selection=ref(ce,'selectionColor')
    diameter=ref(pc,'itemSpacing','open var itemSpacing')
    spacing=ref(pc,'interitemSpacing','open var interitemSpacing')
    dots=ref(pc,'layoutSublayers','open override func layoutSublayers')
    fill=ref(pc,'updateIndicatorAttributes','layer.fillColor = (state')
    readonly=ref(pc,'interaction','self.isUserInteractionEnabled = false')
    create=ref(pc,'createIndicatorsIfNecessary','func createIndicatorsIfNecessary')
    target=ref(ex+'PageControlExampleViewController.swift','pagerViewWillEndDragging','self.pageControl.currentPage = targetIndex')
    minimum=ref(tf,'minimumScale','open var minimumScale')
    alpha=ref(tf,'minimumAlpha','open var minimumAlpha')
    gaps=ref(tf,'proposedInteritemSpacing','func proposedInteritemSpacing')
    zoom=ref(tf,'zoomOut floor','self.minimumScale = 0.85')
    depth=ref(tf,'depth floor','self.minimumScale = 0.5')
    cover=ref(tf,'coverFlow projection','transform3D.m34')
    wheel=ref(tf,'ferrisWheel divisions','let count: CGFloat = 14')
    refs=[title,band,pad,selection,shadow,diameter,spacing,dots,fill,readonly,create,target,minimum,alpha,gaps,zoom,depth,cover,wheel,size,prep,invalid,ruler,snap,slide,gap,dist,timer,pod,spm]
    describe(p,refs,[
        ('caption.font','body','UIFont.TextStyle','读取首选字号',title),('caption.color','white','UIColor','标题',title),
        ('caption.bg.alpha',.6,'alpha','黑色标题带',band),('caption.height',1.5,'× font.pointSize','标题带高度',pad),
        ('caption.inset',8,'pt','左右内缩',pad),('selection.white',.2,'white','选中灰阶',selection),('selection.alpha',.2,'alpha','选中遮层',selection),
        ('shadow.opacity',.75,'alpha','内容层黑影',shadow),('shadow.radius',5,'pt','内容层阴影',shadow),
        ('indicator.diameter',6,'pt','圆点直径',diameter),('indicator.gap',6,'pt','点间净距',spacing),
        ('indicator.normal','gray','UIColor','普通点',fill),('indicator.selected','white','UIColor','当前点',fill),
        ('pager.interval',0,'s','默认关闭自动翻页',slide),('pager.gap',0,'pt','未被变换覆盖时',gap),
        ('pager.distance',1,'page','默认减速距离',dist),('pager.velocity',.3,'velocity.x','自动距离偏置阈值',snap),
        ('transform.minScale',.65,'ratio','线性与重叠',minimum),('transform.minAlpha',.6,'alpha','轮盘非中心点及缩放基值',alpha),
        ('zoom.floor',.85,'ratio','缩出下限',zoom),('depth.floor',.5,'ratio','背页极限',depth),
        ('projection.m34',-.002,'1/pt','封面与立方',cover),('wheel.divisions',14,'count','整圆分段',wheel)],
        desc+'\n\n**分析推断**　相邻图片的露出量提示可横滑，缩放和遮挡把焦点交给中间页。复用时优先保留页距、旋转轴与层级关系，照片题材和阴影可换。只需读文本时优先平移，透视会压窄字形。九种预设按共享数学轨道归为七组。只覆盖 Swift 主实现与两个示例，未覆盖自定义子类、原生运行和循环边界实测。',
        '图片承担主色。Cell 的白字压在黑色 60% 标题带上，选中遮罩的白度和透明度各为 0.2。页点默认白色标当前、灰色标其余，可按状态覆盖填充和描边。所查组件没有统一品牌、警告色或明暗双套表。迁移时测浅色照片上的对比度。',
        '按需创建 UILabel 并取 .body 首选字体。标题带高为字号的 1.5 倍，不能当作排版行高。没有在这里指定固定字族或字重。大字号变化后需复测重新布局与长标题截断。',
        'FSPagerView → UICollectionView → LayoutAttributes → Cell → 图片 / 底部标题。FSPageControl 由宿主并列绑定。布局按容器尺寸计算，没有页面级断点或菜单规范。自动尺寸取容器，示例中立方占双轴 90%，线性及重叠宽 60% 高 75%，轮盘 180×140 pt，封面 220×170 pt。横竖屏改变后重算中心与页距。封面、轮盘、线性及重叠仅横向。\n\n首项留白为视口与卡片主轴尺寸差的一半。步长 S 为卡片主轴尺寸加建议间距，必须为正。负间距允许邻页进入视口。注意建议间距使用配置宽度，automaticSize 的零宽不会自动换成实际宽度参与负间距。标题左右各 8 pt。页点直径与净距分别配置。',
        '内容层黑影，偏移为零，半径 5 pt，不透明度 0.75。背景透明。未见强制圆角、材质模糊或统一边框。阴影叠加与照片解码应分开测量。裁圆角时可将裁切和投影分别放在内外层。',
        '默认信号为圆形 CAShapeLayer。指示图像优先于自定义路径、描边和填充。没有统一图标库。保留页码语义，避免把只读点画成独立操作按钮。',
        'podspec 0.8.3 声明 iOS 9 / Swift 5.3，Package.swift 使用工具链 5.9、iOS 12、Swift 语言版本 5。按所选接入方式核对构建条件。布局失效后为相交候选生成属性，再由 transformer 读中心差除以步长得到 p。每次滚动都可能触发布局委托，在主线程复用 cell，避免在属性计算里解码图片。高刷设备需用 Instruments 检查布局时间、纹理上传和阴影合成。低端可减少可见卡数或关闭透视。均为静态风险判断。',
        '拖动开始取消自动定时，结束再启动。自动距离在 |vx|≥0.3 时给预计页偏置 ±0.35 再舍入。固定距离快速滑动按当前页向前上取整或向后下取整，再加有符号的额外页数。慢速按预计位置舍入。纵向变换虽然存在，吸附辅助逻辑仍引用 x 分量，竖滑需实机验证。示例在将结束拖动时把目标索引传给页点，可能早于停稳。')
    ids=[]
    def track(slug,name,case,effect,props,seq,algo,risk,use,avoid,origin='卡片中心',axis='横向',extra=None):
        point=ref(tf,case,'case .'+case+':')
        ids.append(animation(p,slug,name,'navigation',[point,ruler,gaps,snap,size]+(extra or []),
            effect=effect,trigger=axis+'滚动或程序翻页改变可见项位置 p=(卡片中心−视口中心)/S，S 为主轴尺寸加建议间距。',
            start=seq[0],end=seq[-1],timing=dict(driver='UICollectionView contentOffset，位置采样，无独立时间曲线'),properties=dict(axis=axis,**props),sequence=seq,
            mechanism=algo+' 变换随布局位置同步重算。以下关键帧描述向前翻页的一张入场卡，p 从 1 减到 0，退出卡同时取 p−1。反向滚动直接倒读。',
            interrupt='拖动反向时由新 p 直接求值，无单独的动画队列。复用时清除上一样式的矩阵和层级，避免切换残留。系统减速中断细节未实测。',
            gesture='布局负责吸附，变换器不处理速度。示例的固定时长按钮补间和释放舍入为 Web 改编。',accessibility='未见该分支显式判断减少动态。建议保留页码和键盘翻页，关闭自动播放并直接显示目标页。',
            performance='滚动触发布局失效和可见属性更新。'+risk,use=use,avoid=avoid))
        p['animations'][-1][1]['transform_origin']=origin
    both='横向或纵向'
    track('cover-flow','封面透视扇列','coverFlow','邻卡在两侧转向并后退，中心卡展平。',
        dict(m34=-.002,rotation_max_deg=67.5,z_factor=-.5,gap='−W sin(3π/16)'),
        [dict(p=1,y_deg=-67.5,z_S=-.5),dict(p=.5,y_deg=-47.7297,z_S=-.25),dict(p=0,y_deg=0,z_S=0)],
        'q=clamp(−p,−1,1)，绕 Y 旋转 67.5°·sin(qπ/2)，再沿局部 Z 退 0.5S|q|。zIndex=100−Int(|q|)。分析推断，正弦使外侧角度变化趋缓，中心附近更敏感。CSS 必须把局部深度放在旋转右侧。',
        '检查透视阴影的重绘与邻卡遮挡，限制同时保留的全尺寸纹理。','唱片与图册','需读两侧长标题',extra=[cover])
    track('cube-turn','立方共边翻页','cubic','去页与来页绕相邻边旋转。',dict(m34=-.002,quarter_turn_deg=90,gap=0),
        [dict(p=1,alpha=0),dict(p=.5,y_deg=45,alpha=1),dict(p=0,y_deg=0,alpha=1)],
        '仅 |p|<1 显示。方向 d 为负页取 +1，其余 −1。中心先沿主轴移 d 倍半边长，横向绕 Y 转 pπ/2，纵向绕 X 转 −pπ/2，再局部逆移。层级 Int(10(1−p))。相邻页共享棱的位置可防止接缝漂移。',
        '独立投影的边缘可能出现像素缝。比较不同屏幕比例下半程棱线。','连续展板','图像尺寸不一致的瀑布流','相邻的主轴边中点',both)
    track('wheel-orbit','正反摩天轮','ferrisWheel, .invertedFerrisWheel','相邻卡沿圆弧排列，跨过半页时切换亮度。',
        dict(divisions=14,gap_factor=-.15,alpha_threshold=.5,minimum_alpha=.6,domain=[-5,5]),
        [dict(p=1,alpha=.6),dict(p=.5,alpha=.6),dict(p=0,alpha=1)],
        'a 正向取 1，反向取 −1。T=a·14S/(2π)，θ=a·p·2π/14。抵消直移后中心偏移为 (T sinθ,T(1−cosθ))，卡片转 θ。层级 Int(4−10|p|)。超出 ±5 用原位和层级 0。所有卡仅 |p|<0.5 全亮，半程两张都暗。',
        '只计算候选卡三角函数，注意旋转后裁切边界和多层阴影。','可浏览的封面目录','不宜突然切换强调态的界面','视口中心向下偏移 T 的圆心',extra=[alpha,wheel])
    track('stack-spacing','重叠与线性卡列','overlap,.linear','同一缩放轨道通过不同页距控制邻页露出量。',
        dict(scale_floor=.65,minimum_alpha=.6,overlap_factor=.6,linear_factor=.2),
        [dict(p=1,scale=.65,alpha=.6),dict(p=.5,scale=.825,alpha=.8),dict(p=0,scale=1,alpha=1)],
        'm=0.65，负间距为 −Wm·k，重叠 k=0.6，线性 k=0.2。缩放 max(m,1−(1−m)|p|)，透明度 1−0.4|p|，层级 Int(10(1−|p|))。源码未把远页透明度截到 0.6，迁移时检查渲染器边界。',
        '更短页距意味着更多可见项和混合像素。','商品预览','要求卡片完全不相交的表单',extra=[minimum,alpha])
    track('zoom-out','缩出让位','zoomOut','卡片在离开中心的前 15% 迅速缩小，余程维持下限。',
        dict(scale_floor=.85,minimum_alpha=.6,cross_margin_multiplier=2),
        [dict(p=1,scale=.85,alpha=.6),dict(p=.15,scale=.85,alpha=.6),dict(p=0,scale=1,alpha=1)],
        '仅 |p|≤1 显示，s=max(0.85,1−|p|)。α=0.6+0.4(s−0.85)/0.15。令 A=S(1−s)/2，B=跨轴长度(1−s)/2，主轴附加位移 sign(p)(2B−A)。缩放和透明度同步封顶，跨轴补偿随宽高比变化。',
        '旋转屏幕后重算边距，避免缓存旧尺寸造成跳变。','整页图片切换','需要全程线性缩放',axis=both,extra=[zoom,alpha])
    track('depth-reveal','前页滑开与背页显露','depth','前页完整滑出，背页原位放大。',dict(scale_floor=.5,front_z=1,back_z=0),
        [dict(p=1,alpha=0),dict(p=.5,scale=.75,alpha=.5),dict(p=0,scale=1,alpha=1)],
        '在 −1≤p≤0 保持前景层级 1、原尺寸和自然位移。0<p<1 才抵消 pS，背页层级 0，缩放 1−0.5p，透明度 1−p。其余隐藏。两层分工让前页能主动揭开背页。',
        '两张大图并存，预解码下一张且限制缓存。','分层故事','双向对称的切换',axis=both,extra=[depth])
    track('cross-fade','原位交叠淡换','crossFading','两张卡抵消滚动后按距离改变透明度。',
        dict(alpha_peak=1,offset_factor=-1,visible_z=1),[dict(p=1,alpha=0),dict(p=.5,alpha=.5),dict(p=0,alpha=1)],
        '沿主轴附加 −Sp。|p|<1 时 α=1−|p|，层级 1，其他为透明且层级 Int.min。两层普通 source-over 叠加时半程合成不透明度为 0.75，背景会透出，同层前后顺序也影响颜色。',
        '全幅透明混合需要检查带宽与中途底色。','同构图前后对照','要求恒定亮度的素材',axis=both)
    component(p,'transform-pager','可拖动变换分页器',[prep,ruler,size,slide,timer,gaps,pad,shadow,selection,snap,dist],
        use='图片画廊、内容推荐',structure='FSPagerView → UICollectionView → FSPagerViewCell，布局注入归一化页位置。',
        parameters='默认横向，自动填满，间距 0，默认减速距离 1。标题内缩 8 pt，黑影半径 5 pt，未强制圆角。',
        states='普通、按下高亮及选中，后两者使用覆盖层。未单列 hover、焦点或禁用配色。拖动/减速时持续更新变换。',
        api='数据源提供数量与复用 cell，设置 itemSize、transformer、decelerationDistance，委托读取目标索引，scrollToItem 可程序定位。',
        behavior='开始拖动停止定时器，结束再恢复。把可见卡中心到视口中心的有符号距离除以 S 后交给七组规格。',
        migration='保持间距计算与位置分母一致。横向限定模式切竖屏时检查主轴，切模式先清旧矩阵。',example='已有数据源及已注册 cell 的 pager 上设置 pager.itemSize = CGSize(width: 220, height: 170)，再设置 pager.transformer = FSPagerViewTransformer(type: .coverFlow)。',
        avoid='依赖纵向负间距或零步长的列表',related=ids)
    component(p,'page-indicator','只读分页指示器',[diameter,spacing,readonly,dots,fill,create,target],
        use='把宿主索引投射到点阵',structure='FSPageControl → contentView → 每页一个 CAShapeLayer。',
        parameters='D=itemSpacing 为直径 6，G=interitemSpacing 为净距 6 pt。内容内缩默认零。图像优先，普通灰、选中白。',
        states='默认页 0，可选单页隐藏。交互关闭，未定义悬停、按下、禁用或键盘焦点反馈。',
        api='由宿主写 numberOfPages、currentPage、contentHorizontalAlignment 和状态外观，无点击翻页输出。',
        behavior='创建指示层禁用隐式动作。左起点 0，右为 W−ND−(N−1)G，居中及 fill 为 W/2−floor(N/2)D−floor((N−1)/2)G。示例在拖动将结束时写目标页。',
        migration='保留整数除法以对照偏差。若要几何居中，可改用总宽的一半并标注改编。给宿主暴露当前页语义。',
        example='dots.numberOfPages = 5 后在 pagerViewWillEndDragging 中设置 dots.currentPage = targetIndex。',avoid='可点击导航或超长页码',related=[pid+'.component.transform-pager'])
