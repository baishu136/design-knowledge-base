"""Flutter Slidable, pinned source study of non-dismissible action panes."""
from build import project,component,animation,source,text_file,dump
from author_web import describe

def build_slidable():
    pid='flutter-slidable'
    url='https://github.com/letsar/flutter_slidable'
    sha='1b4bb7a1f26e17b3a5eb3c0fe0f36a066302f70c'
    date='2026-12-28'
    p=project(pid,'source-repositories/flutter_slidable',url,sha,'5.3.0',['Flutter'],['Dart','Flutter widgets','RenderBox','material_ui'],
        '列表项两端的侧滑操作面板。相同滑动量可以驱动固定露出、伸展、整组平移或逐项抽屉。版本取自 master 的 pubspec，不代表应用商店发布状态。',
        dict(ui=['lib/src/slidable.dart','lib/src/action_pane.dart','lib/src/actions.dart'],
        motion=['lib/src/controller.dart','lib/src/action_pane_motions.dart','lib/src/flex_entrance_transition.dart'],theme=['lib/src/actions.dart']))
    assert 'version: 5.3.0' in text_file(p['root'],'pubspec.yaml')
    owner='Copyright (c) 2018 Romain Rastel'
    assert owner in text_file(p['root'],'LICENSE')
    notes='master 浅克隆，115 个 Git blob，git fsck --full 通过。未安装 Flutter 或运行上游脚本。'
    p.update(license='MIT',analysis_date=date,omit_source_text=True,
      legal=owner+'。根目录 LICENSE 采用 MIT，复用原代码的重要部分请保留版权与许可全文。独立浏览器示例不含 Flutter SDK、第三方依赖或原仓截图。',
      metadata=dict(name='Flutter Slidable',branch='master',version_source='pubspec.yaml',priority_modules=p['dirs']['motion']),
      initial_review=dict(branch='master',commit=sha,commit_date='2026-12-27T15:58:44+01:00',verified_blobs=115,notes=notes),
      scan_extensions=['.dart','.yaml','.md','.swift','.kt','.xml','.js','.html'],
      extra_patterns={'flutter-motion':r'AnimationController|Curves\.|Tween|Transition|[Dd]rag|[Mm]otion|[Gg]esture|animateTo|animateBack|[Tt]hreshold|markNeedsPaint'},
      animation_footer='四条轨道共用一页。选择对应模式后左拖、展开或停在半程。未运行 Flutter 原件。')
    dump('projects/'+pid+'/references/acquisition.json',dict(repository=url,commit=sha,commit_date=p['initial_review']['commit_date'],branch='master',project=pid,license='MIT',date=date,notes=notes))
    def f(file,symbol,key=None):return source(p,'lib/src/'+file+'.dart',symbol,key or symbol)
    ctrl=f('controller','SlidableController.defaults','const _defaultMovementDuration')
    extent=f('controller','kDefaultExtentRatio');end=f('controller','dispatchEndGesture','void dispatchEndGesture(')
    prog=f('controller','animateTo','return _animationController.animateTo(');close=f('controller','animateBack','await _animationController.animateBack(')
    pan=f('action_pane','ActionPane','class ActionPane ');limit=f('action_pane','updateThresholds','void updateThresholds(')
    settle=f('action_pane','handleEndGestureChanged','if ((gesture is OpeningGesture')
    slide=f('slidable','Slidable.build','Widget content = SlideTransition(')
    drag=f('gesture_detector','handleDragEnd','void handleDragEnd(')
    base=f('actions','CustomSlidableAction.defaults','const int _kFlex');palette=f('actions','effectiveForegroundColor','final effectiveForegroundColor')
    shape=f('actions','borderRadius','this.borderRadius = BorderRadius.zero');icon=f('actions','SlidableAction.spacing','this.spacing = 4')
    button=f('actions','autoClose','if (autoClose)');width=f('slidable','closeOnScroll','this.closeOnScroll = true')
    refs=[ctrl,extent,prog,close,end,pan,limit,settle,slide,drag,base,palette,shape,icon,button,width,
      f('actions','label','overflow: TextOverflow.ellipsis'),f('actions','padding','padding: padding ?? EdgeInsets.zero'),
      source(p,'pubspec.yaml','environment','environment:')]
    describe(p,refs,[
      ('pane.extent',.5,'ratio','面板占整行主轴比例',extent),('pane.openDivisor',2,'divisor','静止释放的默认开启阈值分母',limit),
      ('pane.closeDivisor',2,'divisor','静止释放的默认关闭阈值分母',limit),('pane.duration',200,'ms','默认开合时长',ctrl),
      ('pane.curve','Curves.ease','Flutter Curve','开合插值',ctrl),('action.flex',1,'weight','操作默认分配权重',base),
      ('action.background','Colors.white','Material','默认操作底色',base),('action.radius',0,'logical px','BorderRadius.zero',shape),
      ('action.spacing',4,'logical px','图标与文本间距',icon),('action.padding',0,'logical px','未传入内距时',f('actions','padding','padding: padding ?? EdgeInsets.zero'))],
      '分析：以同一前景平移揭示次级操作。四种运动的区别在于后层的坐标或约束如何随进度变化。适用于有明确主任务和少量行级操作的列表。',
      '操作默认白底。前景未指定时按 ThemeData.estimateBrightnessForColor 在黑白之间选择。应由宿主显式提供深色背景和业务语义色。示例选用青、橙、紫区分动作。',
      '可传 labelStyle。文本使用省略号溢出，图文并存时纵向排列，间隔默认 4 逻辑像素。图标和字号未统一固定。局部展开时需检查长文裁切。',
      'Stack 中，面板在后，SlideTransition 内容在前。默认横向并使用文字方向，可切换纵向。未发现内置宽屏断点。\n\n设行主轴长度 W、面板比例 e。非删除模式下露出长度 L=|ratio|W，最大 A=eW。默认 e 为 0.5。动作宽按 flex 权重分配，面板在矩形或形状内裁切。',
      '默认操作按钮零圆角，未传 padding 时为零。前景应自行提供不透明背景。Slidable 可选形状裁切，复杂路径需衡量成本。',
      'Icon 可传 iconSize。无图标时允许纯标签。建议补足读屏名称和无需侧滑的入口。',
      'SlidableGestureDetector 归一化拖动距离，SlidableController 管理方向与比例。ActionPane 决定松手目标，motion 决定后层排布。pubspec 声明 Flutter ≥3.47.0、Dart ^3.13.0 和 material_ui ^1.0.0。',
      '默认关闭与开启阈值均是 e/2。静止松手向开时采用 ≥，向关时采用 >。有速度时由识别器传入 primaryVelocity，按方向分类，不能拿浏览器自行设定的速度值当原库阈值。动作执行后默认自动关闭，列表滚动关闭默认启用。')
    variants=[
      ('behind-reveal','固定操作层揭示','BehindMotion','曝光区外的按钮留在最终位置，前景移开后逐渐露出。',
       '后层 Flex 的可见内容由上层裁切与遮挡决定。令第 i 项的最终起点为 bᵢ，任意进度都保持 bᵢ。分析：空间记忆稳定，最适合颜色识别强的操作。',
       '固定布局仍有前景移动和裁切成本。避免把每一帧的比例扩散到整张列表。','少量按钮，位置优先','必须同时展示所有选项的场景'),
      ('stretch-reveal','操作区同步伸展','StretchMotion','面板主轴长度随可见空间增长，全部按钮一起展宽。',
       'AnimatedBuilder 通过 FractionallySizedBox 设置主轴因子 p。横向改变宽度，纵向改变高度。每项分得 pA × 自身权重/权重总和。分析：用户能较早看到操作数量，狭窄阶段可能看不清文字。',
       '每帧变化约束可能引发子项布局。复用不变的 child，限制文本行数，测试大字号。','等宽短标签或图标','复杂富文本或固定长按钮'),
      ('scroll-reveal','操作组整体滑入','ScrollMotion','操作组保持最终尺寸，从面板外随前景一起滑入。',
       'Interval(0,e) 把动画值归一化。SlideTransition 从对齐向量插值到零。以右侧面板为例，组偏移 A(1−p)，组内间距不变。分析：保持主内容和操作组之间的运动连续性。',
       '平移可避免逐帧改变子项宽度。仍需核验裁切和命中位置。','操作顺序稳定且需要完整按钮宽度','希望每个按钮都立即可见'),
      ('drawer-reveal','逐项抽屉展开','DrawerMotion','多个按钮从同一侧边分别移动到自己的位置，前后项部分覆盖。',
       'FlexEntranceTransition 按 flex 预排最终尺寸。右侧面板每项 x=(1−p)A+p bᵢ，左侧则从负自身宽度开始。方向决定绘制顺序，命中测试反序。分析：同一时钟产生不同位移速度，无须人为添加错峰延迟。',
       '附着期监听进度，更新父数据偏移并标记绘制，detach 移除监听。避免在每帧重做完整布局，重叠按钮需核对命中顺序。','需要层叠感的多操作行','没有非零 flex 的子组件')]
    component(p,'action-row','侧滑操作行',refs,use='列表行次级动作',structure='Slidable → Stack → ActionPane 与前景内容 → SlidableAction',
      parameters='默认面板为半行，动作 flex 为 1，图文间距 4，默认动画 200ms。',
      states='关闭、拖动、松手吸附、展开、执行后关闭。可禁用手势。悬停、按压与焦点外观由按钮主题决定，无独立持久选中状态。',
      api='startActionPane、endActionPane、enabled、direction、closeOnScroll、controller。SlidableAction.onPressed 接收上下文。',
      behavior='手势主轴位移除以行长得到有符号比例。根据方向选择面板，按阈值和速度决定开合。示例只展示右侧非删除模式。',
      migration='把开合决策、可见区域和后层动画分开。用相同进度切换四种实现，保证关闭后操作不可聚焦。',
      example='Slidable(endActionPane: ActionPane(motion: const DrawerMotion(), children: [SlidableAction(label: "收藏", onPressed: (_) {})]), child: row)',
      avoid='只有滑动入口的关键操作、与同轴拖拽排序强冲突的条目。',related=[pid+'.animation.'+r[0] for r in variants])
    for slug,title,cls,effect,method,cost,use,avoid in variants:
        links=[f('action_pane_motions',cls,'class '+cls+' '),ctrl,extent,prog,close,end,limit,settle,slide,drag]
        if cls=='DrawerMotion':
            links+=[f('flex_entrance_transition',name,key) for name,key in [('performLayout','void performLayout('),('markNeedsOffsets','void markNeedsOffsets('),('paint','void paint('),('detach','void detach(')]]
        animation(p,slug,title,'gesture',links,effect=effect,trigger='非删除面板拖动或调用控制器打开、关闭',
          start=dict(ratio=0,visible=0),end=dict(ratio='±e',visible='eW'),timing=dict(duration_ms=200,easing='Curves.ease',driver='仅默认程序开合与松手收尾，拖动无固定时长'),
          properties=dict(extent_ratio=.5,open_divisor=2,close_divisor=2,motion=cls,progress='p=|ratio|/e',axis='horizontal by default'),
          sequence=['关闭时前景覆盖操作','拖动时直接映射 p','释放后分派手势','开至 e 或收至 0'],
          mechanism=method,interrupt='控制器在关闭时保护部分重开路径。示例支持进度重定向，半程暂停仅用于对照。未实现全滑删除。',
          accessibility='未在所查 motion 类中发现单独的减少动态策略。示例提供按钮替代与即时收尾，关闭或半开时禁用操作层输入。',
          performance=cost,use=use,avoid=avoid,gesture='默认 e=0.5。无速度时，向开在整行 25% 处可打开，向关到相同位置则关闭。有速度时按方向分类。')
