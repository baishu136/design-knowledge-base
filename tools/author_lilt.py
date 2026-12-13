"""Source notes for the pinned Lilt release. Keep web studies separate from native evidence."""
from build import project, doc, token, source, dump, write, DATE, component, animation

SHA = '3dbdc3fa38260fbc0f96e63da114f181bd12f072'
REPO = 'https://github.com/chhongzh/lilt'
BASE = 'projects/lilt/'
SPRINGS = {
    'Default': (.29, .75), 'Smooth': (.39, .85), 'Snappy': (.31, .8),
    'Bouncy': (.25, .45), 'Interactive': (.14, 1),
    'CursorRelease': (.57, .4), 'CursorLeap': (.63, .45), 'CursorLean': (.35, .7),
    'ChipSpring': (.262, .5),
}


def build_project():
    p = project('lilt', 'source-repositories/lilt-'+SHA[:12], REPO, SHA, 'v0.2.0',
        ['TinyGo', 'embedded', 'ESP32-S3', 'OLED', 'desktop', 'WebAssembly'],
        ['Go 1.27', 'TinyGo', 'Lilt ui/widget', 'tinyfont v0.7.0', 'Ebitengine v2.10.5 (desktop)'],
        '面向微控制器与桌面模拟器的 Go GUI 框架。以 128×64 为逻辑基准，位图字形、单个反色焦点框与可重定向的弹簧共同表达导航和操作结果。',
        dict(ui=['ui','widget','examples/gallery'], themes=['ui/theme.go','examples/gallery/fonts.go'],
             motion=['anim','ui/cursor.go','ui/layers.go','widget'], rendering=['gfx','driver'], examples=['cmd/sim','cmd/docgif','internal/reel']))
    p.update(license='MIT', analysis_date=DATE,
        legal='MIT · Copyright (c) 2026 chhongzh。分发原软件的副本或实质部分时随附版权与许可声明，包括免责声明。下方保存完整许可。单独核查 tinyfont、Ebitengine、驱动及其他第三方素材。本文示例按行为规格独立编写。',
        scan_extensions=['.go','.md','.mod','.html','.css','.yml','.yaml','.py','.sh','.sum','.txt',''],
        extra_patterns={'lilt-motion':r'anim\.|\.SetSpring|\.Jump\(|\.Kick\(|\.Bump\(|\.Shift\(|\.Settled\(|\bSpring\b|TimeScale|[Mm]arquee',
                        'lilt-input':r'HandleKey|[Pp]ointer|[Ff]ocus|[Ss]croll|[Dd]rag|[Gg]esture|[Rr]epeat|[Ll]ean|[Pp]ress|[Rr]elease',
                        'lilt-draw':r'Invalidate\(|Relayout\(|func .*Draw|func .*Update|[Cc]ursor|[Ll]ayer|[Ff]lush|[Ff]rame\(|[Ss]hader|[Gg]radient|[Bb]lur|[Pp]article|[Ss]keleton|[Cc]rossfade'},
        omit_source_text=True,
        metadata=dict(name='Lilt', default_branch_at_scan='dev', tag='v0.2.0',
            priority_modules=['ui/cursor.go','widget/scroll.go','widget/control.go','ui/layers.go','anim/value.go'],
            not_portable=['依赖面板能力的逐像素反色与字体度量','按采样步长外推的 fling','包级可变主题、键盘、波形弹簧池与单一 UI 帧锁']),
        boundary='选取 main 的 v0.2.0，扫描时默认分支 dev 只多出 README 变化，见[获取记录](references/acquisition.json)。覆盖 widget 层 16 个控件或组合、焦点、层栈和数值求解。RadioGroup 随 Radio 说明，Control 是行为基类。未运行上游、未测设备性能。HTML 均为独立行为演示，具体差异与测试范围见各自 example.json。')
    dump(BASE+'references/acquisition.json', dict(repository=REPO, date='2026-12-13', commit=SHA, branch='main', tag='v0.2.0',
        default_branch='dev', dev_at_scan='18201d7f7afc7e713a04abd423c9406fbe20911b',
        compare_at_scan=dict(ahead_by=2,behind_by=0,files=['README.md']),
        tree='1b5e6a9c35b616acfdbe46a60348c5d42d6e672e', tree_truncated=False,
        archive='https://codeload.github.com/chhongzh/lilt/zip/'+SHA, bytes=6734171,
        sha256='9c1f8a24584f25ae3ee7d1a2c6dc775912030495b9e203810ca19506bb1115ff',
        verification='Matched all archive member paths and 130 file byte streams to Git blob SHA-1 in the recursive GitHub tree. AGENTS.md stored as link text. No upstream build or install scripts run.'))
    refs = {}

    def cite(key, path, symbol, anchor=None):
        refs[key] = source(p, path, symbol, anchor)

    for line in """theme ui/theme.go CurrentTheme var CurrentTheme
edge ui/theme.go CursorLead CursorLead  =
geometry ui/geom.go ScaleFor func ScaleFor
base ui/geom.go BaseW/BaseH const BaseW
pixel ui/geom.go Rect.Pixels func (r Rect) Pixels
fonts examples/gallery/fonts.go FitFonts func FitFonts
palette gfx/gfx.go Black/White Black =
lit gfx/gfx.go IsLit func IsLit
canvas gfx/canvas.go Canvas.roundSpans func (c Canvas) roundSpans
draw ui/app.go frame func frame(
lock ui/app.go Do func Do(
boot ui/app.go boot func boot(
flex ui/flex.go Flex.ArrangeChildren func (f *Flex) ArrangeChildren
grid ui/grid.go Grid.columnWidths func (g *Grid) columnWidths
layout ui/layout.go Arrange func Arrange(
focus ui/focus.go finder.better func (f *finder) better
weight ui/focus.go finder.weight return 13*
nav ui/focus.go navigate func navigate
keys ui/input.go inputManager.dispatch func (m *inputManager) dispatch
pointer ui/input.go inputManager.pointer func (m *inputManager) pointer
poll ui/keypoll.go NewKeyPoller func NewKeyPoller
cursor ui/cursor.go Cursor.update func (c *Cursor) update
lead ui/cursor.go edgeSpring func edgeSpring
press ui/cursor.go Cursor.pressed func (c *Cursor) pressed
highlight ui/cursor.go Cursor.draw func (c *Cursor) draw
stack ui/layers.go layerStack.add func (s *layerStack) add
away ui/layers.go layer.away func (l *layer) away
place ui/layers.go layer.place func (l *layer) place
layerpaint ui/layers.go layer.Draw func (l *layer) Draw
back ui/layers.go layerStack.back func (s *layerStack) back
close ui/layers.go layerStack.close func (s *layerStack) close
prune ui/layers.go layerStack.update func (s *layerStack) update
spring anim/spring.go Spring.coefficients func (s *Spring) coefficients
band anim/spring.go RubberBand func RubberBand
step anim/value.go Value.step func (v *Value) step
set anim/value.go Value.Set func (v *Value) Set(
tick anim/scheduler.go Step func Step(
loop lilt.go run func run(
desktop driver/desktop/desktop.go Update dt := min(
driver driver/sh1106/sh1106.go Device.Display func (d *Device) Display(
reel internal/reel/reel.go Record func Record(
module go.mod module module github
intro README.md 简介 框架与硬件无关
ctrl widget/control.go Control.run func (c *Control) run
dots widget/control.go drawDots func drawDots
shake widget/control.go shake func shake
opts widget/options.go HoldToConfirm func HoldToConfirm
button widget/button.go NewButton func NewButton
hold widget/button.go Button.Update func (b *Button) Update
cut widget/button.go Button.CursorShape func (b *Button) CursorShape
done widget/button.go Button.done func (b *Button) done
check widget/toggle.go NewCheckBox func NewCheckBox
radio widget/toggle.go NewRadio func NewRadio(
choose widget/toggle.go Radio.choose func (r *Radio) choose
mark widget/toggle.go mark.Draw func (m *mark) Draw
select widget/select.go NewSelect func NewSelect
open widget/select.go Select.open func (s *Select) open
chip widget/chip.go NewChip func NewChip
fill widget/chip.go Chip.Draw func (c *Chip) Draw
choice widget/chip.go NewChoice func NewChoice
toggles widget/chip.go NewToggles func NewToggles
row widget/chip.go chipRow func chipRow
report widget/chip.go report func report
list widget/list.go NewList func NewList(
item widget/list.go NewListItem func NewListItem
wait widget/list.go ListItem.Update func (li *ListItem) Update
scroll widget/scroll.go NewScroll func NewScroll
wave widget/scroll.go Scroll.wave func (s *Scroll) wave
reveal widget/scroll.go Scroll.Reveal func (s *Scroll) Reveal
arrow widget/scroll.go Scroll.ArrowScroll func (s *Scroll) ArrowScroll
drag widget/scroll.go Scroll.HandlePointer func (s *Scroll) HandlePointer
thumb widget/scroll.go thumb func thumb
label widget/label.go NewLabel func NewLabel
marquee widget/label.go Label.Update func (l *Label) Update
input widget/input.go NewInput func NewInput
edit widget/input.go Input.report func (in *Input) report
keyboard widget/keyboard.go SoftKeyboard.Open func (k *SoftKeyboard) Open
key widget/keyboard.go SoftKeyboard.press func (k *SoftKeyboard) press
drawer widget/drawer.go NewDrawer func NewDrawer
dialog widget/dialog.go NewDialog func NewDialog
toast widget/dialog.go Toast func Toast(
timer widget/dialog.go toast.Update func (t *toast) Update""".splitlines():
        cite(*line.split(' ', 3))

    def links(keys):
        return [refs[k] for k in dict.fromkeys(keys.split())]

    def note(name, keys, body):
        doc(p, name+'.md', body.strip(), links(keys))

    def design(name, keys, body):
        note('design-language/'+name, keys, body)

    design('overview','intro theme highlight layerpaint keys ctrl step marquee dots',"""
Lilt 用同一棵节点树承接硬件按键和桌面指针。上游 README 明说手感参考 osu!lazer 与 iOS。以下优先级是分析，适用于小屏菜单、设备参数和遥控器界面。

1. **先认出焦点。** 视线跟随唯一反色框，按下先收缩。持续的选中值另用点、方块或短横线表示。移动焦点不会代替确认。
2. **把空间留给值。** 标题吃掉剩余宽度。尾部既放值，也能暂借给等待反馈。只有文字溢出才需要移动。多项选择可下沉到抽屉。
3. **用轮廓承担层级。** 稠密正文区平铺，边框留给输入、按钮和浮层。在不能反色的设备保留强调色描边。圆角大小、字体档位可以按面板重选。
4. **按轨道选择数学模型。** README 的弹簧概括需结合源码理解。光标边缘使用指数趋近，长文字匀速前进，等待点使用正弦，回程或落位才常用二阶弹簧。

从[颜色](colors.md)、[字形](typography.md)、[间距](spacing.md)、[材质](materials.md)、[图标](icons.md)、[布局](layout.md)进入，跨框架前读[调度与性能](../architecture/overview.md)。""")
    design('colors','theme palette lit highlight input drawer dialog',"""
默认 CurrentTheme 是暗底亮字。Background 为黑，Foreground 与 Accent 都为白，Muted 是不透明的 128 灰。后三者分别服务正文与线条、不可反色设备上的焦点、占位与次要标题。Input 写入文字后从 Muted 切回 Foreground。未在默认主题中发现独立浅色表、自动明暗切换或成套成功和错误色。

对于采用 gfx.IsLit 的一位屏，3R+6G+B≥1280 时点亮，默认 Muted 恰好达到阈值。分析可知该路径上 Muted 与白字可能同样亮。

分析建议将角色分开映射。彩色屏替换 Accent 时同时检查反色路径，在单色屏用叉、勾和位置补足灰度损失。Panel 的背景色与正文同源，不能只依赖色差区分弹层。""")
    design('typography','theme geometry fonts label marquee keyboard',"""
常规字形取 notosans.Notosans12pt，小字取 proggy.TinySZ8pt7b。名称表示字体资源，不能据此写死 CSS 字号、字重或行高。Label 缓存物理字宽，除以 scale 参与测量，在内容框垂直居中后加 ascent 落基线。短文按 align 分配剩余宽，溢出改用裁剪与滚移。

gallery.FitFonts 是示例层选择。scale 至少 1.5、2.25、3.25 时分别用 FreeSans 常规/小字 12/9、18/12、24/18。低于 1.5 不主动改写。分析建议先测目标字符集的位图覆盖和行高，再定可见行数，尤其检查键盘预览尾部。""")
    design('spacing','theme geometry pixel flex grid list item chip',"""
默认行内左右 4、上下 1。按钮左右 6、上下 2。弹层框内四边 2。主题 Gap=2，ListItem 的标题与尾件另设 4，List 为滚动条右留 3。Chip 的下方比上方多出 2 给标记。上述单位均为逻辑像素。

Flex 的主轴与交叉轴按方向交换，Grid 支持 Fixed 与 Fr。物理宽度取 round(right×scale)−round(left×scale)，高度同理。分析建议对共享边界取整，避免相邻单元独立四舍五入留下细缝。""")
    design('materials','layerpaint theme canvas highlight draw',"""
弹层通过 FillRoundRect 与 StrokeRoundRect 分两步绘制。普通半径 Dp(3)，抽屉先取整再翻倍，贴屏边向外延伸半径加一个物理像素，把该侧圆弧移出屏幕。焦点半径受宽高的一半限制。画布把圆角拆成行跨度，反色能力可选。

这些轨道未见实时模糊、半透明遮罩或投影。分析建议保留清晰的实心遮挡和轮廓。网页 difference 混合只能近似反色，在复杂底图上需另测对比度。""")
    design('icons','button mark dots key',"""
Button.Draw 在中心附近用两段直线绘勾，横向最远到 ±4，叉的端点偏移 ±3。CheckBox 与 Radio 用 9×9 标记区的方形或圆形区分。等待点半径 1、中心间隔 5。软键盘用 ^、<、123、abc、OK 等文字键。

分析建议先确保单色低分辨率下的笔画连续，保留文字标签或外部可读状态。不能从这些局部绘制推导统一矢量图标库。""")
    design('layout','base geometry boot layout flex grid place stack close prune select open list draw',"""
~~~text
root 物理尺寸 ÷ scale
 ├─ fullPage → Flex / Grid → List → Scroll 的 column → ListItem → Label + trailing
 ├─ Drawer / Dialog → panel inset → title / content / actions
 ├─ 全局 Cursor（单独绘制）
 └─ Toast（最后绘制）
~~~

这是组合示意。基准 128×64，scale 取 min(W/128,H/64)×zoom，非正时取 1。宽屏多出横向逻辑空间，竖屏多出纵向空间。检查的路径未定义手机式窗口断点或自动旋转重建。弹层先测内容，再按边缘或中心摆放，顶底抽屉横向占满，左右抽屉纵向占满。Dialog 与 Toast 的可用区各边留 4。

设置菜单可沿 Select.open 阅读。列表高度取 min(条数×行高, 0.8×屏高−标题高−面板上边距)，更多选项依靠滚动。页面进入时旧页左移，完全覆盖且静止后隐藏。退出恢复旧焦点。分析建议极小视口先校验扣减后的高度，长说明分屏，不要挤占确认区。""")
    note('interactions/overview','keys pointer focus weight nav poll ctrl lock edit check choose row report back',"""
**按键。** 先从根到焦点预览，再从焦点向上冒泡。领取 Press 的节点继续收到 Repeat 和 Release。未被领取的方向键和 Back 交给导航。Fires 接受每次 Repeat 或未重复且未取消的 Release。NewKeyPoller 默认去抖阈值 2，首重复等待 0.2 s，间隔从 0.07 s 逐次乘 0.9，最低 0.03 s。导航比较静止位置、方向与投影带，再按 13×主轴距离²+侧向距离²等条件择优。

**指针。** 悬停命中可聚焦祖先会改变焦点，按下派发 OK Press。位移 |dx|+|dy| 达到 4 后才尝试交给拖动处理器。成功接管会给原控件一次 Canceled Release。长按达到阈值已触发的任务不能靠松手撤销。

**并发。** Control.run 忙时拒绝重复提交。回调在 goroutine 内执行，完成后 ui.Do 进入帧间临界区。布尔/单选等控件先写新值，回调报错回滚。Input 忙时继续改缓冲，成功再追报最新值，失败会回到旧值。分析建议另设版本号保护长编辑，切页时明确取消在途工作。Busy 与禁用样式是两个概念。""")
    note('architecture/overview','module loop desktop draw lock layout step spring tick set driver canvas prune wave reel',"""
### 一帧如何产生

Go 1.27 模块。主循环与 desktop 驱动的 dt 上限均为 0.1 s。ui.frame 在 frameMu 下依次排空输入、更新可见节点、回收层、anim.Step、按需布局与首焦点、更新光标。needsDraw 为假则跳过绘制，否则清屏，画非 Toast 层、光标、Toast，再 Flush。ui.Do 不可嵌套。Offset 运动一般走重绘，文字变更会 Relayout。internal/reel.Record 提供 silent 录制路径，未在本次运行。

### 求解与中断

Response 是响应参数（秒），不规定结束时刻。ω=6.2831855/Response，k=ω²，c=2ζω，ζ 为 Damping。没有独立质量字段。以 x=当前位置−目标表示误差，将 dt×TimeScale 拆成 floor(dt缩放后×240)+1 个等长子步，先更新 v，再更新 x。Ease 分支清零速度，误差乘 expNeg(ωdt)，源码用 Padé 近似和重复平方，参数大于 16 返回 0。默认 |x|<0.05 且 |v|<0.5 吸附，控件可改精度。Set 换目标保留速度，Jump 直接定位清速，Shift 只移当前值，Kick 叠加速度。Get 叠加父值，Current 只读自身。

### 性能推断与验证建议

active 初始容量 64，静止时交换删除，容量可增长。TimeScale=0 不等同于安全跳到终态，控件计时器仍读原 dt。建议减少动态时显式落位并保留可读状态。分开量化 CPU 积分、节点遍历、填充与面板传输，在目标设备采集输入到 Flush 的延迟分布和发送字节。SH1106 可从 Display 的页处理检查实际流量。固件不能预设浏览器合成线程或 GPU。高刷新下复查按采样外推的拖动，低端先关波形、减少刷新与移动文字。未测 FPS、内存或设备温升。""")

    def value(path, needle, name, val, unit, use, theme='default'):
        token(p, name, val, unit, use, source(p,path,name,needle), theme)

    for name, val, unit, use in [
        ('Background','gfx.Black','color','窗口和面板背景'),('Foreground','gfx.White','color','正文和边框'),
        ('Muted',[128,128,128,255],'RGBA8','提示和抽屉标题'),('Accent','gfx.White','color','无法反色时的焦点边框'),
        ('Font','notosans.Notosans12pt','bitmap','正文资源'),('SmallFont','proggy.TinySZ8pt7b','bitmap','次级文本'),
        ('Radius',3,'logical px','基础圆角'),('RowPadding',[4,1],'logical px (x,y)','行内边距'),
        ('ButtonPadding',[6,2],'logical px (x,y)','按钮内边距'),('Gap',2,'logical px','组合间距'),
        ('PanelPadding',2,'logical px','弹层四边内距')]:
        value('ui/theme.go','\t'+name+':','theme.'+name,val,unit,use)
    for name, val in [('Black',[0,0,0,255]),('White',[255,255,255,255])]:
        value('gfx/gfx.go',name+' =','gfx.'+name,val,'RGBA8','默认主题基础色')
    for name,(response,damping) in SPRINGS.items():
        path = 'ui/theme.go' if name.startswith('Cursor') else 'widget/chip.go' if name=='ChipSpring' else 'anim/spring.go'
        for key, val, unit in [('Response',response,'s'),('Damping',damping,'ratio')]:
            value(path,'Response: '+str(response)+', Damping: '+str(damping), name+'.'+key,val,unit,name+' 弹簧'+('响应参数' if key=='Response' else '阻尼比'))
    for line in """ui/theme.go CursorLead.Response 0.22 s 前缘指数趋近 Response: 0.22
ui/theme.go CursorTrail.Response 0.52 s 后缘指数趋近 Response: 0.52
ui/cursor.go pressDepth 3 px 按下每边水平内收 pressDepth =
ui/cursor.go leapHeight 3 px 切页抬升冲量基准 leapHeight =
ui/cursor.go leapGrow 2 px 抬升时横向扩张 leapGrow
ui/cursor.go leanFactor 0.12 ratio 指针偏移系数 leanFactor =
ui/cursor.go leanMax 3 px 指针跟随上限 leanMax
ui/input.go dragSlop 4 px 拖动竞争阈值 const dragSlop
ui/layers.go popupMargin 4 px 居中及提示外距 popupMargin =
ui/layers.go backPeek 8 px 普通层返回预移 backPeek =
ui/layers.go backNudge 6 px 首页边界反馈 backNudge =
widget/scroll.go scrollStep 16 px 方向键滚动量 scrollStep
widget/scroll.go revealMargin 2 px 显露焦点留边 revealMargin =
widget/scroll.go flingFactor 8 multiplier 松手位移外推 flingFactor =
widget/scroll.go waveSteps 8 count 错峰分档 waveSteps =
anim/spring.go RubberBandCoefficient 0.55 ratio 过界压缩 var RubberBandCoefficient
widget/control.go loadingDelay 0.15 s 忙碌反馈门槛 const loadingDelay
widget/button.go resultHold 1.2 s 结果驻留 const resultHold
widget/toggle.go markSize 9 px 选择标记 const markSize
widget/chip.go chipBarH 2 px 下划线高度 chipBarH =
widget/chip.go chipGrow 0.25 ratio 下划线超调额外上限 chipGrow =
widget/chip.go chipStagger 0.15 ratio 横排错峰 chipStagger =
widget/dialog.go toastHold 2 s 提示驻留计时 const toastHold
widget/label.go marqueeSpeed 24 logical-px/s 匀速前进 marqueeSpeed =
widget/label.go marqueePause 1 s 两端停顿 marqueePause =
widget/label.go marqueeGap 2 px 尾字余量 marqueeGap""".splitlines():
        path,name,v,unit,use,needle = line.split(' ',5)
        value(path,needle,name,float(v) if '.' in v else int(v),'logical px' if unit=='px' else unit,use)

    def control(slug, name, keys, motions, use, tree, params, states, api, feedback, migration, example, avoid):
        common = '焦点随可聚焦祖先移动，指针悬停可换焦，OK 按下压缩全局光标。未见该控件独立的 hover 或 disabled 皮肤。'
        component(p,slug,name,links(keys+' theme pointer press'),use=use,structure=tree,parameters=params,
            states=states+('' if slug in ('toast','label','scroll','list') else common),
            api=api,behavior=feedback,migration=migration,example=example,avoid=avoid,
            related=['lilt.animation.'+m for m in motions.split()])
        p['components'][-1][1]['keywords']=['OLED','TinyGo',*name.split(),*motions.split()]

    control('button','Button 按钮与长按确认','button hold done cut opts ctrl dots shake','hold-confirm busy-result cursor-press',
        '需要确认的设备命令或异步保存。','裁剪 Box → 居中 Label，另画等待点与结果符号。','前景描边，半径 3，内边距 6×2，进度精度 0.002。',
        'idle 可触发。Busy 拒绝重入。短成功直接复位，慢成功显示勾，失败显示叉并横抖。',
        'NewButton(text, opts…)。OnClick 回调可返回 error，SetHold 接受 time.Duration。',
        '普通确认在未取消的 Release 触发。长按每帧累加，达到 1 当帧触发一次。CursorShape 从左裁去已完成宽度。',
        '将任务状态、按键是否仍按住和结果计时独立保存。取消输入不能撤销已启动的回调。',
        'widget.NewButton("Save", widget.HoldToConfirm(time.Second), widget.OnClick(func() {}))',
        '不要为所有按钮硬编码长按时间，启用后应提供替代确认路径。')
    control('list-item','ListItem 设置行','item wait ctrl dots shake','busy-result cursor-press',
        '标题与一个尾值共同触发操作。','可聚焦横向 Flex → Grow=1 标题 + 可替换尾节点。','行内距 4×1，间距 4，交叉居中并裁剪。',
        '空闲显示尾件，忙时拒绝重复激活，慢任务让位给三点。','SetTrailing 移除旧尾件，OnClick 可报错，衍生控件优先用 activate。',
        '尾件 Snappy 向上离场，完成从下方回位。错误给行的 Bouncy 横向速度冲量。',
        '为加载反馈预留固定端区并使用同一行作为命中区。',
        'widget.NewListItem("Sync", widget.Trailing(widget.NewLabel("Off")))',
        '标题和尾部要独立操作时需另定焦点与事件归属。')
    control('list','List 垂直菜单','list item scroll wave reveal focus lead highlight','scroll-wave cursor-glide cursor-press',
        '用方向键浏览长于视口的菜单。','List 内嵌纵向 Scroll，内容是 Column，可追加 ListItem。','宽高 Rel(1)，右边距 3，其余为 0。',
        '本身不绘制悬停、按下、选中或禁用皮肤。行焦点触发显露。','NewList、Column、ui.Add，子行负责 OnClick。',
        'Reveal 使用静止目标几何，容器先跳，内容子项用相反位移吸收变化，焦点条另行追踪。',
        '区分滚动位置、行的暂时偏移与焦点矩形，避免求解器追逐自身的中间帧。',
        'menu := widget.NewList()\nui.Add(menu.Column(), widget.NewListItem("Sound"))',
        '没有在此结构发现虚拟化，超长数据先验证测量和遍历成本。')
    control('scroll','Scroll 滚动视口','scroll drag arrow wave thumb band','drag-fling scroll-wave',
        '单轴或双轴浏览超出视口的内容。','裁剪 Box → 单个内容节点 → 可选子项，上层绘制条。','启用轴以 Unbounded 测量，默认 stagger 0.2，箭头步长 16。',
        '空闲、拖动捕获、越界、回弹。没有自身选中或禁用皮肤。','NewScroll(content, axes)、SetStagger、SetScrollBar、ScrollPosition 与 Reveal。',
        '移动时内容和滑块 Jump，释放用末次位移外推。键盘会优先让邻近可见候选接焦。',
        '保留有界位置与额外拉伸量，按主方向仲裁嵌套手势。',
        'widget.NewScroll(widget.NewLabel("Wide log"), widget.ScrollHorizontal)',
        '基于最后两次采样的外推对采样率敏感，不能当作每秒速度。')
    control('label','Label 溢出文字','label marquee geometry fonts','marquee',
        '在狭窄区域内保留一行完整名称。','叶节点测量字宽，裁剪至 ContentRect。','基线按 ascent 修正，默认主字体与前景色，align 大于 0.5 从尾部显示。',
        '默认仅聚焦祖先下滚动，也可 Always。自身无按下、悬停、禁用或选中皮肤。',
        'SetText、SetFont、SetAlign、SetColor、SetMarquee，纯展示无提交事件。',
        '换文本重测并重新开始，失焦时回零。字宽不超过框时静止。',
        '缓存字形度量，布局变化重新算行程。减少动态时允许用户手动查看全文。',
        'widget.NewLabel("Track", widget.MarqueeMode(widget.MarqueeAlways))',
        '不适合多行段落。SetFont 会重测，不能假定它也重置阶段。')
    control('checkbox','CheckBox 复选行','check mark item ctrl shake','mark-fill busy-result',
        '一个独立开关。','ListItem → 方框 mark。','标记边长 9，圆角 2，方心边长 2×fill−1。',
        'checked 初值直接落位，释放先切换，异常恢复旧布尔值。','Checked、SetChecked、OnChange(bool,bool) 后接 OnClick，前一个失败则短路。',
        'Bouncy 控制中心方块，错误时同时回滚与横抖。','将聚焦、业务勾选和写回中分开。',
        'widget.NewCheckBox("Wi-Fi", true, widget.OnChange(func(old, next bool) {}))','互斥值应使用 RadioGroup。')
    control('radio','Radio 单选行与 RadioGroup','radio choose mark ctrl item','mark-fill busy-result',
        '多行中选一个持久值。','每行继承 ListItem，RadioGroup 保存索引与成员。','9×9 圆框，中心实心圆半径 fill−1。',
        '选中索引决定初态。组忙时拒绝新选，出错恢复旧索引。','NewRadioGroup(selected)、NewRadio、Select、组 OnChange(int,int) 与行 OnClick。',
        '组先改所有 mark，触发行执行回调。重选同一索引时跳过 change，仍可能 click。',
        '把互斥锁和选中值放在组，加载反馈放到被操作行。',
        'g := widget.NewRadioGroup(0)\nwidget.NewRadio(g, "Low")\nwidget.NewRadio(g, "High")',
        '动态排序前保存稳定 ID，源索引按注册顺序分配。')
    control('select','Select 底部选项列表','select open drawer radio list ctrl','drawer-slide mark-fill',
        '主页面只显示当前值，进入二级界面单选。','ListItem 尾部小字 → Bottom Drawer → List → RadioGroup。','选项列表以屏高 80% 扣除标题和上内距为上限。',
        '越界索引显示空串。打开后若索引有效则聚焦当前项。','Selected、SetSelected、OnChange(int,int) 与 OnClick。',
        '选中即关闭抽屉并刷新尾值，随后执行回调，失败改回旧值并抖动主行。',
        '在弹层之外保存提交快照与恢复焦点的入口。','widget.NewSelect("Mode", []string{"Eco","Fast"}, 0)',
        '多选或必须在弹层里改错的流程不适合即选即关。')
    control('chip','Chip 文字标记','chip fill ctrl','chip-fill cursor-press',
        '在短标签下标出持久状态。','可聚焦 Box → Label + 居中短横线。','左右 3、上 1、下 3，横线高 2。',
        '默认 off，SetOn 才改状态，单独点击不会自动翻转。','On、SetOn、OnClick，组合场景还会调用内部 pick。',
        '选中值驱动 fill，等待点会暂时代替横线。','把受控状态与点击事件分离，在外部明确决定是否切换。',
        'c := widget.NewChip("Air")\nc.SetOn(true)','不要把裸 Chip 绑定为自动切换控件。')
    control('choice','Choice 横向单选','choice row report fill ctrl','chip-fill scroll-wave',
        '紧凑单行模式选择。','横向 Scroll → Gap=2 的 Row → 一组 Chip。','宽 Rel(1)，关闭滚动条，错峰 0.15。',
        '初始选中 Jump 到位。同值或忙时忽略新选择。','Chosen、Choose、Chips、OnChange(int,int)。',
        '先改整组，目标 Chip 借用行的加载状态，失败撤销并抖动整排。','用单个索引派生每项视觉状态，保留独立键盘焦点。',
        'widget.NewChoice([]string{"AM","FM"}, 1)','Choose 本身不保证索引合法。')
    control('toggles','Toggles 横向多选','toggles row fill report ctrl','chip-fill scroll-wave',
        '同一行组合多个独立选项。','横向 Scroll → Chip 数组与共享 Control。','行间距 2，错峰 0.15，用 uint32 表示选集。',
        '默认全关，忙时忽略新动作，允许零项或多项。','Mask、SetMask、SetOn、OnChange(uint32,uint32)。',
        '每项对应位 1<<i，回调失败按旧掩码恢复全组。','给持久化位分配固定含义，在更新后核对掩码再提交。',
        't := widget.NewToggles([]string{"A","B","C"})\nt.SetMask(5)','超过 32 项无法靠这一掩码无损往返。')
    control('input','Input 单行编辑','input edit keyboard ctrl dots','busy-result drawer-slide',
        '接收字符设备或屏上输入法的短文本。','带边框的 Box → 全宽 Label + 等待点。','行内距 4×1，半径 3，空值用 Muted。',
        '空、编辑、忙、重报与失败还原。忙时仍可录入。','SetText 同步 text 与 reported，用户编辑经 OnChange(string,string) 报告，OK 打开 ui.TextInput 或 Keyboard。',
        '成功后检查最新文本，失败恢复该轮 from。退格按 UTF-8 码点移除。',
        '异步保存要区分视图缓冲和已报告值，产品需要保留新输入时另做失败合并。',
        'widget.NewInput("Name", widget.OnChange(func(old, next string) {}))','不等同于完整 IME 或按字素簇删除。')
    control('keyboard','SoftKeyboard 软键盘','keyboard key input drawer','drawer-slide cursor-glide',
        '没有外接键盘时输入英文或符号。','底部 sheet → 小字预览 → 字母层或数字符号层 → 功能行。','行间距 1，预览内距 2×1、半径 2，层切换/空格/完成 grow 为 1.5/4/1.5。',
        '打开复制目标到 rune 缓冲。Shift 在下一个小写字母上消费，切层保留缓冲。',
        'Keyboard.Open 接收 ui.TextTarget，OK 写入 SetText 并 Pop，返回不提交。',
        '预览末尾增加下划线，溢出对齐末端。键本身在有效释放时生效。',
        '让临时编辑状态归弹层所有，提交时只写一次目标。','widget.Keyboard.Open(widget.NewInput("Alias"))',
        '包级 Keyboard 持有单一目标。直接传 Input 会用 SetText，同用户编辑触发 report 的包装路径有别。')
    control('drawer','Drawer 四边抽屉','drawer place away stack layerpaint back close','drawer-slide',
        '以屏边承载次级任务。','纵向 Flex，按需添加弱色小标题。','贴边一侧内距为零，其他边沿用 PanelPadding。可见圆角为 2×Dp(Radius)。',
        '打开接管模态焦点，Back 可预移，退出先恢复下层输入。','NewDrawer(edge,title)、Open、Close、TitleHeight。',
        '底顶占满宽，左右占满高。离场方向由 edge 决定。','先测内容得到离屏距离，渲染结束再卸载。',
        'd := widget.NewDrawer(widget.Bottom,"Mode")\nui.Add(d, widget.NewButton("OK"))\nd.Open()',
        '未见交互式拖拽停靠点，不宜当作可任意半展开的 sheet。')
    control('dialog','Dialog 模态确认','dialog place away stack button done close','dialog-drop busy-result',
        '少量互斥动作与短提示。','纵向 Flex → 居中标题 → 可选小字消息 → 等权按钮行。','宽 Rel(1)，外框可用区各边留 4，间距 2。',
        '首个可聚焦项接焦。按钮成功关闭，失败保留弹层。','NewDialog(title,message,buttons…)、Open、Close，构造器设置各按钮 after。',
        '从上缘进入，使用 Default。长消息 MarqueeAlways，Back 走层栈。',
        '将业务结果与关闭动作绑定，恢复触发项焦点，退出节点不接收新操作。',
        'widget.NewDialog("Apply?", "Audio", widget.NewButton("OK")).Open()',
        '慢任务成功可以在勾停留结束前关闭，重要结果另行持久显示。')
    control('toast','Toast 非模态提示','toast timer place away stack draw close','toast-slide marquee',
        '短暂反馈保存或切换结果。','带行内距的小字 Label → 非模态 Toast 层，画在焦点上方。','底边距 4，计时 2 秒，溢出常滚动。',
        '没有悬停、按下、选中、禁用或焦点状态。重复调用请求关闭前一条。','widget.Toast(text)，无返回值，lastToast 引用最近一条。',
        '从下方进入，在计时越过阈值时关闭。旧层退出与新层进入可重叠。',
        '使用实例身份清理计时器，保留底层交互与辅助技术提示。',
        'widget.Toast("Saved")','长文可能来不及滚完，关键错误应可再次查看。')

    build_motion(p, links)


def build_motion(p, links):
    def motion(slug,name,category,keys,demo,curves,effect,trigger,start,end,timing,props,phases,
               how,interrupt,perf,use,avoid,reduce,gesture=None,origin=None):
        timing['spring'] = {s:dict(response_s=SPRINGS[s][0], damping_ratio=SPRINGS[s][1], mass=None)
                            for s in curves.split()} or None
        trail = 'spring step set tick draw'
        animation(p,slug,name,category,links(keys+' '+trail),effect=effect,trigger=trigger,start=start,end=end,
            timing=timing,properties=props,mechanism=how,interrupt=interrupt,gesture=gesture,sequence=phases,
            accessibility='未在该路径发现系统减少动态接入。迁移建议 '+reduce,
            performance=perf,use=use,avoid=avoid)
        spec=p['animations'][-1][1]
        spec.update(transform_origin=origin,related_resources=['lilt.component.'+demo,'lilt.example.component-'+demo,'lilt.architecture.overview'],
                    example_paths=[BASE+'components/'+demo+'/examples/demo.html'],keywords=['TinyGo','OLED',*curves.split(),*name.split()])
        spec['example_note']='关联 HTML 只演示选定行为。原生轨道与迁移差异见组件 example.json。'
        spec['guide_extra']=f'\n\n[独立 HTML 行为演示](../../components/{demo}/examples/demo.html) · [差异及实测范围](../../components/{demo}/examples/example.json) · [求解器与帧调度](../../architecture/overview.md)'
    motion('cursor-glide','Cursor 四边反色焦点','focus','cursor lead edge highlight focus weight','list','',
        '光标朝移动方向伸展，再由较慢的后缘收拢。','焦点目标或屏幕可见矩形变化',
        {'edges':'原四边，首次取新框中心'}, {'edges':'目标可见矩形，失焦收至旧目标中心'},
        dict(easing={'kind':'Ease / expNeg(2πdt/Response)','lead_response_s':.22,'trail_response_s':.52}),
        dict(edges=['left','top','right','bottom'],min_extent=1,paint='invert or Accent stroke'),
        ['屏幕与裁剪祖先求交，完全不可见时回到未裁框','CursorShaper 修整','以新旧中心差决定两轴快慢边','更新四值，再叠加压缩和偏移'],
        '按每轴中心差的符号选择前缘，零差时两边都用 Lead。Ease 分支每步清零速度，误差按指数缩小。分析认为不同收敛率能产生方向性，省去延时队列。移植时保持屏幕空间常驻层，先换目标再画边界。',
        '中途反向按前一目标中心重新分配快慢边。失焦收缩，再获焦从新中心 Jump。宽或高不足 1 不绘。',
        '每次沿祖先求裁剪，反色需面板支持。缓存静态祖先，避免在浏览器逐行交替读写布局。','键盘、遥控器菜单','没有稳定焦点目标的自由手绘','立即显示目标轮廓并保留键盘焦点。',origin='各边独立，首次从中心展开')
    motion('cursor-press','Cursor 压缩、倾斜与跃迁','press','press highlight cursor edge nav stack','button','Interactive CursorRelease CursorLeap CursorLean',
        'OK 先压缩，释放有回摆。切层时上抬并横向扩张。','OK、方向键、指针或模态切换',
        {'press':0,'lift':0},{'press':'按住 1，释放 0','lift':0},
        dict(precision_press=.01),dict(press_depth=3,leap_height=3,leap_grow=2,lean_factor=.12,lean_cap=3,key_lean=2),
        ['Press → Interactive','Release → CursorRelease','Leap → lift.Bump(3)','draw 合成各轨道'],
        'in=3×press−2×lift/3，水平方向每边收 in，垂直每边收 in/2，整体再移 (shiftX,shiftY−lift)。Bump 按幅度×ω×e 加速度冲量。分析认为快速压下与低阻尼释放可区分接触和松开，迁移时单独保存 press、lift 与 shift。',
        '换曲线并 Set 新目标，保留未耗尽的速度。方向键会清除指针来源，取消释放依然回弹。',
        '偏移只改变绘制位置。低算力可去掉悬停偏移和跃迁，保持确认边界。','焦点式按键反馈','要求指针和轮廓逐像素一致的编辑器','用稳定反色与按住标记代替摆动。',
        '每轴指针相对目标中心的差乘 0.12 后限制在 ±3，再与手动 Lean 相加。','光标中心')
    motion('hold-confirm','Button 长按裁切确认','hold','hold button cut opts done cursor','button','Snappy',
        '保持按住时从左到右消耗焦点框。','设置正的 hold 并在 idle、非忙时按下 OK',
        {'progress':'当前值，初次 0'},{'progress':1,'fired':True},
        dict(hold_s=None,easing='蓄力逐帧线性累加，回退 Snappy'),dict(precision=.002,cut='W × clamp(p,0,1)'),
        ['holding=true','每帧 Jump(current + dt/hold)','达到 1 设置 fired 并执行','提前释放或结果结束后向 0 收敛'],
        'CursorShape 将目标左边界右移 cut 并从宽度扣除同量。实际框还由四边跟随。业务触发读 progress，不能等可见框消失。分析建议将阈值计时与绘制进度分开，跨平台由事件控制一次性闩锁。',
        '提前松开会 Set(0)，快速再按可从尚未回零的 Current 继续。达到阈值之后松手不能撤销已提交动作。hold=0 改走普通释放。',
        '每步要求重画光标，通常无需重排。后台暂停后避免补算不可见时间。','耗时确认操作','只有点击输入或必须立即响应','保留可读倒计时和等价的二次确认。','拖动接管发送取消释放，已触发任务不自动取消。','右边界固定')
    motion('busy-result','Control 延迟等待与结果换位','feedback','ctrl dots shake button hold done wait edit','button','Snappy Bouncy',
        '短成功不显示结果。慢请求进入三点等待，按钮完成后勾或叉从下方换入。','存在回调且通过 Busy 守卫',
        {'state':'idle','label_y':0},{'state':'idle','label_y':0},
        dict(delay_ms=150,result_hold_ms=1200,repeat='等待期间按 elapsed 更新'),dict(kick_x=-260,amplitude=2,angular_speed=7,phase_step=.8,gap=5,radius=1),
        ['Busy 立即生效','elapsed≥0.15 s → loading，Label 目标 −H','错误或慢成功 → result 从 0 到 1','驻留 1.2 s 后 result 到 2，Label 从 +H 返回'],
        '三点 i=−1,0,1，向上 2×|sin(7t−0.8i)|。t 从 Busy 开始。结果 y=cy+(1−result)H。错误另对 X Kick(−260)。ListItem 只换尾件，Input 叠加等待点。分析认为等待门槛可减少闪烁，保留独立状态和单一时钟即可移植。',
        'Busy 时 run 拒绝重入。回调经 ui.Do 完成，错误即使很快也会显示。after 可提早关弹窗。调度器不会替业务取消 goroutine。',
        '只在慢等待时重复重绘三点，检查慢总线下的清屏成本。不要在帧锁内等待 IO。','异步提交与局部失败','需要精确百分比的长下载','静态忙碌文案与结果播报，去掉抖动。')
    motion('scroll-wave','Scroll 焦点距离错峰','scroll','wave reveal arrow scroll row thumb','list','Default Snappy',
        '父容器先到新位置，离焦点越远的行越晚收拢。','Reveal 或键盘滚动改变目标偏移',
        {'parent':'previous','child_shift':0},{'parent':'to','child_shift':0},
        dict(easing='按距离拉长 Response，同帧启动'),dict(wave_steps=8,stagger=.2,chip_stagger=.15,scroll_step=16,reveal_margin=2),
        ['d=to−oldTarget','父 Jump(to)','子 Shift(−d)','子值各自回归目标，滑块用 Snappy'],
        'k=min(|index−focus|,7)，无焦点取 0。响应秒数为 0.29×(1+stagger×k)，阻尼比 0.75。无子项时让内容自身 Shift。分析认为反向补偿能消除父级跳位，移植应以静止矩形计算 Reveal。',
        '再次滚动叠加 Shift，保持当前速度。全局 waveSprings 每轮重填，多个不同 stagger 的滚动区共享同组地址，需测试相互影响。',
        '一次波形遍历直接子项并查焦点，不等于虚拟列表。低端长列表可只保留单一内容偏移。','方向键分行浏览','精密同步表格或大规模虚拟列表','直接落位并显露聚焦行。')
    motion('drag-fling','Scroll 拖动、橡皮筋与外推','gesture','pointer drag band thumb wave','scroll','Default Snappy',
        '滚动边缘压缩越界距离并缩短滑块，释放按最后位移外推。','越过输入阈值且主轴可滚动',
        {'pos':'dragFrom','step':0},{'pos':'clamp(pos+8×step,0,limit)','pull':0},
        dict(easing='跟手 Jump，释放走 wave'),dict(slop=4,fling_factor=8,rubber_band=.55,thumb_floor=4,compressed_floor=2),
        ['记录起点与有界位置','Move 将 raw 分成 pos 和 over','Jump 跟手并缓存 step','Up 外推、清 pull、apply'],
        'raw=dragFrom+start−pointer，位置先限界。附加量 R=sign(over)×view×(1−1/(1+0.55×|over|/view))，view 非正时为零。内容偏移 −pos−R。条长 max(max(view²/(view+limit),4)−越界量,2)。分析建议保持限界与视觉阻力分离。',
        '新按下重置起点与 step。已接管的移动不再发给原按键。原 Scroll 分支只列 Down、Move、Up，移植要补 pointercancel。',
        '拖动按样本 Jump，step 没除以 dt。高刷新与合并事件会改变甩动距离。测采样间隔，速度归一化属于改编。','小屏触控浏览','要求真实物理速度的惯性滚动','保留跟手，释放立即限界。','|dx|+|dy|≥4 才尝试捕获。纵向含相等，横向需更大。末步为 last−current。')
    motion('marquee','Label 端点停留与弹性回读','text','label marquee geometry','label','Default',
        '文字停一下，匀速移到末尾，停留后弹回。','文字实际溢出且 Always 或祖先聚焦',
        {'phase':'holdStart','scroll':0},{'phase':'holdStart','scroll':0},
        dict(delay_ms=1000,end_pause_ms=1000,repeat='条件成立时循环',easing='前进线性，返回 Default'),
        dict(speed=24,gap=2,over='textWidth/scale + 2 − contentWidth'),
        ['holdStart 1 s','forward 到 over','holdEnd 1 s','back 至 Settled'],
        '只有 over>2 才启动。前进取 min(24t,over)，因此净行程时间取决于字宽。align>0.5 时绘制偏移为 over−scroll。分析认为停顿便于读首尾，移植时让返回轨道单独判断静止。',
        '换文本或模式 restart，失焦或不溢出时按阶段复位。返回中不累计下一轮起点停留。',
        '字宽测量缓存，滚动时逐帧裁剪绘字。限制同时运行的 Always 文本数量。','单行长标题','关键信息必须立即可读','提供可手动横滚的全文或多行详情。')
    motion('mark-fill','CheckBox 与 Radio 中心填充','selection','mark check choose ctrl','checkbox','Bouncy',
        '边框保持原位，中心方块或圆点弹出。','mark.turn 或错误恢复旧选项',
        {'on':0},{'on':1},dict(precision=.01),dict(size=9,overshoot_limit=1.3,fill_ratio=.29),
        ['改业务值','Set(1 或 0)','取整生成像素半径','错误还原并叠加行抖动'],
        'f=Round(clamp(on,0,1.3)×物理边长×0.29)。f>0 时方心边长 2f−1 或圆心半径 f−1。分析认为保留固定框有助于辨识未选项，迁移时只缩放内部图元。',
        '初始已选 Jump(1)。回滚换目标不重置速度，Radio 按组更新，Busy 防止竞争。',
        '仅绘少量基本图元。低分辨率取整会压缩可见中间态，检查细线闪烁。','布尔和互斥选择','非离散的进度显示','直接显示最终图形和选中语义。',origin='标记中心')
    motion('chip-fill','Chip 居中弹性下划线','selection','chip fill choice toggles report row','choice','ChipSpring',
        '下划线从文字中点向两侧长出，允许有限超调。','SetOn 改变选中状态',
        {'fill':0},{'fill':1},dict(precision=.01),dict(bar_height=2,grow=.25,stagger=.15),
        ['组计算新值','Set 目标','居中绘横条','等待时改画三点，出错撤销'],
        'w=min(fill×labelW,1.25×labelW,chipW)，x=(chipW−w)/2，y=H−3，物理宽度正值才画。分析认为以字宽为基准便于适配不等宽项，迁移时限制最大值以免越界。',
        '同状态不重复启动。Choice 构造时直接 Jump，运行中两项分别朝 0 和 1 运动。Toggles 失败按旧位集恢复。',
        '不改变文本布局。横排另有 Scroll 波形，保留常驻节点可避免反复分配。','不等宽单选或多选','需要跨项连续滑块的指示器','直接切换短横线。',origin='标签水平中心')
    motion('page-stack','Push 页面视差与返回预移','navigation','stack back close prune away edge','list','Smooth CursorLeap',
        '新页从右进入，旧页退到负三分之一屏宽。按返回先预移再决定离场。','已有页面时 Push 或 Back',
        {'new_x':'W','old_x':0},{'new_x':0,'old_x':'−W/3'},
        dict(),dict(parallax_divisor=3,peek=8,root_divisor=2,root_nudge=6),
        ['保存焦点','新页 Jump(W) 后 Set(0)，旧页 Set(−W/3)','覆盖稳定后隐藏旧页','Pop 恢复旧页、退出页向 W'],
        '首屏没有下层时不做右侧入场。Press 让顶层沿 away 偏移 8，首页减半。取消只复位，首页无法关闭时 Bump(6) 并 Nudge 光标。分析认为视差帮助分辨层级，迁移时拆开输入栈与可见层。',
        'close 跳过已经 exiting 的层，先恢复旧焦点，两轴 Settled 后才 Remove。快速再次 Pop 可作用于下一可关闭层。',
        '重叠期两页都可能重绘。只有静止整页覆盖才隐藏旧层，检查深栈的内存与布局。','小屏分级导航','同一面板内的轻量选择','立即换层并恢复焦点。','Back 按键预移，无连续拖拽进度。')
    for slug,name,keys,demo,spring,effect,offset,props,life,abort,use,avoid in [
        ('drawer-slide','Drawer 贴边滑入','drawer open','drawer','Smooth',
         '四边抽屉沿对应法线进入，贴边圆角延伸到屏外。','bottom: H−y+1 / top: −bottom−1 / left: −right−1 / right: W−x+1',
         dict(radius_multiplier=2,peek=8),'首次布局后按 frame 确定 away。按 Back 向外预移。分析建议延迟到测量后再建立起点，避免首帧闪现。',
         '取消 Back 返回原位，确认立即归还焦点。','屏边次级菜单','依赖拖动分段吸附'),
        ('dialog-drop','Dialog 上方落入','dialog done','dialog','Default',
         '居中对话框从上方落下，竖向用 Default 代替 Smooth。','−frame.Bottom()−1',
         dict(margin=4,peek=8),'中心位置按实测高度计算。按钮 after 只在 err=nil 时关闭。分析认为略低阻尼有助于突出新的决策区。',
         '按钮失败保留面板。Back 仍可单独关闭，异步返回时需防止重复关闭。','阻断式确认','后台无须回应的通知'),
        ('toast-slide','Toast 底部提示替换','toast timer','toast','Smooth',
         '底部非模态提示从下方进入，绘制顺序高于反色框。','H−frame.Y+1',
         dict(margin=4),'计时从 Update 开始，跨过 2 s 时关闭，入场包含在计时内。分析建议用单个计时归属标识，避免老消息误清新消息。',
         '新 Toast 主动关闭上一条，旧层到时只在身份相同时清 lastToast。无焦点转移。','短状态提示','必须持久显示或响应的错误')]:
        motion(slug,name,'overlay',keys+' place away layerpaint stack close back prune',demo,spring,effect,
            'Open 后首次 ArrangeChildren 或 Close',{'offset':offset},{'offset':0},
            dict(hold_ms=2000) if demo=='toast' else {},props,
            ['测量并放置','Jump(away) 后 Set(0)','关闭时 Set(away)','两轴 Settled 后移除'],
            life+' 移植时保持静止布局，单独驱动平移。',abort+' 退出期间不再充当活动层。',
            '首次测量依赖布局。动画中可见下层和圆角面板仍要重绘，评估面板总线开销，勿假定独立合成层。',
            use,avoid,'直接切换可见性，保留焦点语义或消息播报。')
    go_example(p)

def go_example(p):
    folder = BASE+'animations/cursor-glide/examples/'
    file = 'edges.go'
    spec = next(s for key,s,_ in p['animations'] if key=='cursor-glide')
    spec['example_paths'].append(folder+file)
    spec['related_resources'].append('lilt.example.edges')
    spec['guide_extra']+=' · [独立 Go 数值例](examples/README.md)'
    diff = '用 float64 和 math.Exp 独立重写水平双边收敛。上游为 float32 的 expNeg 近似，本例省略焦点树、裁剪、按压、首次展开和屏幕绘制。'
    dump(folder+'example.json',dict(schema_version='1.0',id='lilt.example.edges',project='lilt',
        name='Go 双边焦点重定向',animation_id=spec['id'],entry_file=file,files=[file],
        classification='original-reimplementation',license='Independent example, upstream MIT. See projects/lilt/LICENSE-NOTES.md',
        upstream_repository=REPO,upstream_commit=SHA,upstream_license='MIT',sources=spec['sources'],
        scope='一维矩形追踪与快速反向',differences=diff,requirements='Go 标准库，无外部模块',
        verification=['original-reimplementation','unverified'],runtime_scope=None,visual_runtime_verified=False))
    write(folder+'README.md',f"""# 双边焦点的最小数值例

original-reimplementation · 未编译。依据[行为规格](../spec.json)编写，依赖 Go 标准库。在本目录执行 `go run edges.go`，每行依次为步号、左边和右边。初始区间 [0,24] 向右，模拟第 6 步起改向左。观察前后缘互换时的宽度变化。步长 1/60 秒和示例区间仅用于本次演示。

{diff} 迁移到二维时对 Y 轴各做一次，两个轴独立判方向。请核对[上游声明](../../../LICENSE-NOTES.md)与[来源](../source-reference.md)。""")
    write(folder+file, """// original-reimplementation | Lilt behavioral reference, upstream MIT
// https://github.com/chhongzh/lilt/tree/"""+SHA+"""
// Copyright (c) 2026 chhongzh (upstream). See ../../../references/UPSTREAM-LICENSE.txt.
package main

import (
    "fmt"
    "math"
)

type span struct{ low, high float64 }

func advance(current, target span, direction, dt float64) span {
    a, b := 0.22, 0.22
    if direction > 0 {
        a = 0.52
    } else if direction < 0 {
        b = 0.52
    }
    approach := func(x, end, response float64) float64 {
        delta := (x - end) * math.Exp(-2*math.Pi*dt/response)
        if math.Abs(delta) < 0.05 {
            return end
        }
        return end + delta
    }
    return span{approach(current.low, target.low, a), approach(current.high, target.high, b)}
}

func main() {
    current := span{0, 24}
    target := current
    var direction float64
    for step := 0; step < 60; step++ {
        if step == 0 || step == 6 {
            next := span{72, 112}
            if step == 6 {
                next = span{8, 32}
            }
            direction = (next.low + next.high) - (target.low + target.high)
            target = next
        }
        current = advance(current, target, direction, 1.0/60)
        fmt.Printf("%d %.3f %.3f\\n", step, current.low, current.high)
    }
}
""")
