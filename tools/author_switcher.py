"""Fixed-source author data for the two CSS reference pages. Offline generation."""
from build import ROOT, DATE, project, source, token, doc, animation, component, dump, text_file
import hashlib

PID='smooth-option-switcher'
SHA='190a9fca0dcaed44767b723cfc2edb179d6dfdc8'
REPO='https://github.com/zhoulinhua0-star/'+PID
DIR='skills/'+PID+'/'
REF=DIR+'references/'
BASE='projects/'+PID+'/'
CSS=REF+'styles.css'
PRO=REF+'production.css'
LICENSE='MIT (upstream original contributions only; video excerpts excluded)'
DEMO='animations/primary-glide/examples/'
A=PID+'.animation.'
C=PID+'.component.'
E=PID+'.example.nested-selector'
R=PID+'.reference.browser-checks'
MODES=['primary-glide','submenu-expand','billing-glide']
CURVE=[0.34,0.96,0.6,0.99]
SCOPE='无头 Chromium 156 的两份静态参考页，覆盖选中、插值、键盘与减弱动态。快速往返出现误命中，详见运行记录。'
ORIGINS={
    'O':'上游称视频可见的代码',
    'D':'上游称图解给出的声明，选择器上下文由上游还原',
    'R':'上游补足的缺失值',
    'A':'上游为独立演示页添加',
    'P':'上游无障碍变体新增',
}


def build_project():
    p=project(PID,'source-repositories/'+PID+'-'+SHA[:12],REPO,SHA,'1.0.0',['Web'],
        ['HTML radio / label','CSS nesting',':checked ~','CSS Transitions'],
        '双层互斥选项与常驻滑块：方案切换时，右侧说明原位展开成计费周期。分析对象是 Agent Skill 随附的两份 Web 参考页。',
        dict(ui=[REF+'example.html', REF+'accessible.html'],themes=[CSS,PRO],motion=[CSS,PRO],
             guidance=[DIR+'SKILL.md',REF+'README.md',REF+'production.md'],tests=[DIR+'scripts/verify.cjs']))
    p.update(license=LICENSE,analysis_date=DATE,runtime_scope=SCOPE,omit_source_text=True,
        runtime_coverage='reference-pages-tested-with-limitations',
        doc_status='见[浏览器验证记录](../references/browser-checks.md)。',
        animation_footer='\n\n[运行证据](../../references/browser-checks.md) · [独立示例](../primary-glide/examples/README.md)',
        scan_extensions=['.html','.css','.cjs','.md','.json','.yaml',''],
        extra_patterns={'selector-motion':r':checked|focus-visible|translate|scale\(|cubic-bezier|z-index|\.menu-slider|\.slider|opacity:|getAnimations|currentTime|reducedMotion'},
        metadata=dict(name='Smooth Option Switcher',version_source='.claude-plugin/plugin.json',
            runtime_evidence='references/browser-probe.json',
            priority_modules=['plan-switcher','submenu-expand','billing-glide'],
            not_portable=['视频还原片段没有获得额外 MIT 授权','hidden 单选框、固定 ID 与 name、演示页的低对比色和全局样式','过渡中的 z-index 不宜兼任点击权限开关']),
        boundary='[浏览器验证与已知问题](references/browser-checks.md) · [可直接打开的中文示例]('+DEMO+'switcher.html) · [示例说明与截图]('+DEMO+'README.md)\n\n'+SCOPE+' 1.0.0 来自插件清单。独立示例与上游页面分开验证。未安装上游 Skill，未核验原视频帧或其他浏览器。')
    p['legal']=f"""[上游许可边界]({REPO}/blob/{SHA}/README.md#5-mit-license)只将仓库原创贡献列入 MIT。Copyright (c) 2026 zhoulinhua0-star，插件清单署名 Linhua Zhou。复制或实质性使用这些贡献时保留版权及许可全文。

[上游来源说明]({REPO}/blob/{SHA}/{REF}README.md)将视频归于原子软糖At 的[方案切换组件教程](https://www.bilibili.com/video/BV1g3t96kEEF/)。其中还原的视频片段保留第三方权利。不要把整份参考 HTML、CSS、录屏或截图视为获得 MIT 再分发授权。O/D/R/A 是上游对材料的分类，不代表本库逐帧复核或逐行作了授权判断。

本目录保留来源链接、属性事实、状态分析和测试数据，候选扫描省略源码行。中文示例由本库按行为独立编写，采用不同结构和视觉样式。所附截图仅展示该示例。此标记不会将上游许可扩展到其他作品。"""
    ref=lambda path,symbol,needle=None:source(p,path,symbol,needle)
    css=lambda selector:ref(CSS,selector)
    guide=ref(DIR+'SKILL.md','## Preserve the interaction')
    scope=ref(DIR+'SKILL.md','## Start with the project')
    plugin=ref('.claude-plugin/plugin.json','version','"version": "1.0.0"')
    rights=ref('README.md','## 5. MIT License')
    ref('LICENSE','Copyright (c) 2026 zhoulinhua0-star')
    notes=ref(REF+'README.md','## Directly observed evidence')
    reconstruction=ref(REF+'README.md','## Reconstructed, not extracted')
    added=ref(REF+'README.md','## Standalone additions and limitations')
    markup=ref(REF+'example.html','mode + version','name="mode"')
    layers=ref(REF+'example.html','visual wrapper','class="btn-wrapper"')
    accessible=ref(REF+'accessible.html','fieldset.switcher-field','<fieldset')
    hide=ref(PRO,'#free:checked ~ #monthly')
    focus=ref(PRO,'#free:focus-visible')
    reduce=ref(PRO,'@media (prefers-reduced-motion: reduce)')
    screen=ref(PRO,'width: min(')
    native=ref(REF+'production.md','## Native controls and focus')
    responsive=ref(REF+'production.md','## Geometry and responsiveness')
    instances=ref(REF+'production.md','## Scoped instances and framework integration')
    flat=ref(REF+'production.md','## Flat two- or multi-option adaptations')
    wrapper=css('.btn-wrapper {')
    content=css('.main-content {')
    free=css('.free-wrapper {')
    label=css('.premium {')
    menu=css('.version-menu {')
    dot=css('.dot {')
    inner=css('.menu-slider {')
    outer=css('.slider {')
    mode=css('#premium:checked ~ .btn-wrapper {')
    period=css('#premium:checked ~ #monthly:checked')
    yearly=css('#premium:checked ~ #annual:checked')
    endpoint=css('#annual:checked ~ .btn-wrapper .menu-slider')
    author_tests=ref(REF+'verification.md','## Passed checks')
    rapid=ref(DIR+'scripts/verify.cjs','rapid round trips','// Rapid reversals')
    add_tokens(p)

    doc(p,'design-language/overview.md',"""## 先选交互层级

参考页把一个有条件的次级选择装进主选项原有的占地。选 Free 时，右侧可见缩小的月付和年付说明。进入 Premium 后，该说明变成两个等分的目标。一个黑色底块指示方案，一个浅色底块指示周期。返回 Free 保留上次周期。

**上游明确建议**沿用宿主颜色、尺寸和排版。只需要月付与年付二选一时，可保留单组原生单选框和一个滑块。扁平多项属于迁移建议，仓库没有相应的第三套可运行控件。

**分析**　可辨识之处是次级操作从原位长出，外框始终稳定。两个指示器和文字层保留身份，便于中途改向。黑白、圆角和三层投影可以替换。隐藏了父标签时仍应保留父选项名称和焦点落点。需要链接导航、独立开关或多行选项时换用其他交互。

## 检索入口

- [方案组件](../components/plan-switcher/README.md)与[周期子组件](../components/billing-menu/README.md)
- [主滑块](../animations/primary-glide/README.md) → [原位展开](../animations/submenu-expand/README.md) → [次滑块](../animations/billing-glide/README.md)
- [色彩](colors.md) · [文字](typography.md) · [间距](spacing.md) · [材质](materials.md) · [图标](icons.md) · [布局](layout.md)
- [实测风险](../references/browser-checks.md)与[独立实现](../animations/primary-glide/examples/README.md)

## 如何读证据

Token 名是本库为检索所取。CSS 使用直接声明。source-verified 只表示固定仓库中有该值。每项 video_provenance 保留上游的证据层级，O 代表可见源码，D 代表图解，R 代表上游还原，A 代表独立页面补充，P 代表独立无障碍版的增量。没有在本库重新核对视频。""",
        [scope,guide,markup,notes,reconstruction,added,flat,rights])
    doc(p,'design-language/colors.md',"""## 选中由底块与文字共同表示

| 角色 | 参考版 | 无障碍版覆盖 |
|---|---|---|
| 页面 / 外轨 / 描边 | #fff / #FAFAFA / #e4e4e4 | 沿用 |
| Free 在黑色主滑块上 | #EFEFEF | 沿用 |
| 浅底上的非活动主项和收起预览 | #acacac | #666 |
| 展开后未选周期 / 已选周期 | #b8b8b8 / #000 | 沿用 |
| 主滑块 / 次滑块 | #000 / #FAFAFA，上游还原 | 沿用 |
| 键盘焦点 | 无自定义可见环 | #1769d2 |

production.css 在 styles.css 之后加载。Free 时预览文字继承右半区颜色，展开时周期各自有更具体的规则。没有暗色切换或成功、警告、危险色系统。Token 的 light 表示演示页背景环境，variant 区分基础声明与覆盖层。

**分析**　浅底非活动文字与装饰圆点需随宿主背景校验。变暗的文字不能替代键盘焦点。移植深色主题时先配对滑块底色与其上的前景，再检查过渡中间帧。""",
        [wrapper,free,label,inner,outer,mode,period,ref(PRO,'color: #666'),focus])
    doc(p,'design-language/typography.md',"""body 的演示字体为 700、16 CSS px、Arial 及 sans-serif 后备。上游报告字体未从视频辨认，行高没有单独给出。没有标题或正文级别表。

Premium 的 8px 顶部内边距为下方的缩小预览留出位置。周期字在收起时随父层缩放到 0.6，布局字号未改。分析上，16 × 0.6 仅是几何等效值，不能作为新字号或实际字形高度。

**迁移建议**　先测试最长本地化文本和系统字号，再决定是否保留预览。若两列装不下，给次级组选独立行，保留现有选择，避免硬裁切。""",
        [css('font: 700'),label,menu,added,responsive])
    doc(p,'design-language/spacing.md',"""外轨声明 395 × 52px、3px 内边距、1.5px 边框，border-box 来自上游补充。主文字层占定位包含块，主滑块占普通流内容区的一半。两者不能共用按外宽除二得到的绝对位移。

设边框盒宽 W，实际单边边框 b，内边距 p。分析推导的主滑块宽为 (W − 2b − 2p) / 2，右侧菜单宽约为 (W − 2b) / 2。次滑块宽为菜单宽的 48%，左右端点各留 2%。文字半格中心是 25% 和 75%，次滑块中心是 26% 和 74%。偏差为菜单宽的 1%，换宽度后需重验。

收起时子项 gap 8px，点宽 4px，展开时同时趋零。两项均为上游补足的起始数值。""",
        [wrapper,content,label,menu,dot,inner,outer,endpoint,responsive,reconstruction])
    doc(p,'design-language/materials.md',"""外轨与滑块采用 999px 胶囊圆角。外轨用 1.5px 实线和三层黑色外投影。按水平偏移、垂直偏移、模糊半径、扩展半径、透明度排列如下。

| x | y | blur | spread | alpha |
|---:|---:|---:|---:|---:|
| 0 | 6 | 12 | 0（省略） | 0.10 |
| 0 | 20 | 40 | −5 | 0.08 |
| 0 | 20 | 60 | −10 | 0.06 |

长度单位为 CSS px。没有动画化这些阴影，也没有实时背景模糊。Premium 标签淡出，圆点收窄并淡出，次滑块显现。分析上，宽软阴影扩大绘制范围，密排多个实例时应测重绘和裁切。opacity 为零的节点仍需单独处理点击。""",
        [wrapper,inner,outer,mode,reconstruction])
    doc(p,'design-language/icons.md',"""两份页面均用文字表达选项。居中的分隔点是文本字符，随展开收起。无障碍版给圆点和两个滑块加了 aria-hidden。此处没有图标库、SVG 尺寸表或图标按钮状态可提取。迁移时保留文本名称，分隔点无需成为单独的焦点。""",
        [layers,accessible,dot,mode])
    doc(p,'design-language/layout.md',"""## 组件树与点击区域

```text
body 居中（无障碍版外包 fieldset / legend）
├─ mode 单选组：Free、Premium
├─ version 单选组：Monthly、Annual
└─ 外轨
   ├─ 绝对定位内容 z=100
   │  ├─ Free 标签
   │  └─ 右半区
   │     ├─ Premium 原尺寸标签 z=200 → 1
   │     └─ 周期行 z=150
   │        ├─ 月付、点、年付
   │        └─ 绝对定位次滑块
   └─ 普通流主滑块
```

这是一页一个控件的参考。没有窗口导航、侧栏、浮层路由或方向断点。参考版 body 使用 100vh 最小高度，横向溢出被隐藏，395px 为声明宽度，flex 可能压缩。无障碍版取消遮蔽，fieldset 的宽度取 395px 与视口宽减 32px 的较小值，子轨占满。320px 视口实测为 288px。

**分析**　嵌入侧栏时视口可能远宽于容器，需增加父级约束。等分滑块要求单行，两列变成不等宽时必须重算各段几何。圆角外焦点环应在祖先裁切区内留空间。上游没有专门处理 RTL。""",
        [markup,layers,wrapper,content,label,menu,inner,outer,accessible,screen,responsive])
    doc(p,'architecture/overview.md',"""## 包装与运行边界

.claude-plugin/plugin.json 给出 1.0.0 和作者，SKILL.md 是适配指导，agents/openai.yaml 描述技能入口。实际视觉实现集中在 references。无需安装该插件即可单独查看页面。

| 页面 | 读取顺序 | 实现范围 |
|---|---|---|
| example.html | styles.css | 还原演示，原生嵌套 CSS、hidden 单选框 |
| accessible.html | styles.css 后接 production.css | 原生可聚焦表单、响应宽度与减少动态 |
| scripts/verify.cjs | Node、Playwright、浏览器 | 开发验证，页面不依赖这个脚本 |

四个 input 与视觉层必须同父且顺序满足后续兄弟选择器。原生 checked 由浏览器持有。标签负责触发，样式负责投影。框架接入时给每个实例独立的组名和关联 ID，CSS 状态选择器同步更新。仅包住四个 input 会破坏跨兄弟匹配。

**迁移建议**　在宿主组件内以 (plan, rememberedCycle) 为唯一状态，选择结果通过 change 上报。动画节点保留身份，无需数组重排、计时器或每帧读取 DOM。生产版仍需要支持嵌套 CSS 的浏览器或宿主构建期展开。""",
        [plugin,ref(DIR+'agents/openai.yaml','display_name'),guide,markup,accessible,instances,rapid])
    doc(p,'interactions/overview.md',"""## 状态转移

| 输入 | 方案 | 记忆周期 | 生效周期 |
|---|---|---|---|
| 初始化 | Free | Monthly | 无 |
| 点击右半区预览 | Premium | Monthly | Monthly |
| 选择 Annual | Premium | Annual | Annual |
| 等稳定后返回 Free | Free | Annual | 无 |
| 等稳定后重开 | Premium | Annual | Annual |

生效周期是迁移时的业务投影。上游两个页面都没有结算逻辑。参考版 radio 只有 id 和 name，未设置显式 value。无障碍版有 value，CSS 隐藏不会自动禁用表单项。提交前仅在 Premium 时读取周期。

参考版的 hidden 输入无法用键盘访问。无障碍版使用 fieldset、legend、视觉隐藏和 focus-visible。Tab 到主组，方向键选择 Premium，Tab 进入次组，方向键改周期，Shift+Tab 回主组。收起时移除次组输入的显示，保留 checked。宿主主动收起时先将焦点移回主组。

**实测风险**　层叠顺序也参与插值，收起早期的点击可能落到旧标签。[运行记录](../references/browser-checks.md)区分了真实连点和暂停采样。**迁移建议**　点击权限由逻辑状态立即决定，视觉位置、缩放和透明度自行收尾。不要等 transitionend 才提交选择。""",
        [markup,accessible,hide,focus,reduce,native,mode,rapid,author_tests])

    component(p,'plan-switcher','方案分段选择器',[markup,layers,wrapper,content,mode,accessible,focus,hide,native,instances],
        use='二选一方案，只有付费档需要周期。包含一个常驻的计费子组件。',
        structure='两个原生单选组在前，外轨包含文字层与普通流滑块。左右各占一半，右侧叠放父标签与子组件。',
        parameters='外框 395×52px，内距 3px，描边 1.5px，圆角 999px，主底黑、轨道近白。无障碍版视口左右合计预留 32px。',
        states='默认 Free 和 Monthly。悬停仅显示指针，按下无独立缩放或选中逻辑，标签激活才改值。选 Premium 后主底向右。未定义禁用皮肤。参考版 hidden 无键盘焦点，无障碍版在 Free 或右容器显示蓝色焦点环。',
        api='输入为 mode 和 version 两组 checked。输出是浏览器原生 change 和当前选中项，没有上游 JS 回调接口。示例无提交处理。',
        behavior='Free 文色与主滑块同步起动。右侧标题消失，保留节点与周期。进入和退出均可重触发，层叠交接有短时误命中风险。',
        migration='实现 selectPlan(plan) 并保持 rememberedCycle。主控应在子项消失前恢复焦点。每个实例隔离 radio 名和 label 引用。',
        example='初始 (free, monthly) → 激活右半区 → (premium, monthly) → 选择年付 → (premium, annual)',
        avoid='不适合独立多选、网页链接导航、可换行选项集。禁用和错误态需由宿主实现。',
        related=[C+'billing-menu',A+'primary-glide',A+'submenu-expand',E,R])
    component(p,'billing-menu','计费周期子选择器',[markup,menu,dot,inner,mode,period,yearly,endpoint,hide,accessible,native],
        use='依附于 Premium 的月付和年付选择，收起时保留当前值并作为预览。',
        structure='version-menu 包含两个等分标签、分隔点和一个绝对定位浅色底块。组输入在视觉层前方，菜单不是独立弹窗。',
        parameters='相对右半区占满，收起显示 0.6 倍，gap 8px，点宽 4px。次底块为菜单的 48%×80%，横向 left 在 2% 和 50% 间切换。',
        states='默认月付，展开后选中项黑字，另一项 #b8b8b8。收起时未显示选中底。悬停和按压没有独立状态动画，未声明 disabled。无障碍版在对应可见标签画焦点环。',
        api='mode 控制可见性，version 控制左右位置。周期 change 不自动改变方案。生产示例有明确 value 与可读名称。',
        behavior='收起时保留版本单选状态，稳定后再次进入恢复旧位置。收起中的点击可能穿到周期标签。禁用动画时最终选中仍应正确。',
        migration='把 rememberedCycle 与 effectiveCycle 分开。次组隐藏时屏蔽焦点和点击，切勿靠透明度禁用命中。没有次级含义时改为单组。',
        example='(premium, annual) → 选 Free → 内部仍为 annual，业务结果不含周期 → 重开恢复 annual',
        avoid='不能独立承担多级导航、浮层菜单或单独价格提交。与主控共用固定 ID 的多实例会冲突。',
        related=[C+'plan-switcher',A+'billing-glide',A+'submenu-expand',E,R])

    access='参考页使用 hidden，无键盘路径或减少动态规则。无障碍版保留原生单选语义，focus-visible 映射到可见区域。reduce 时 production.css 取消所有相关 transition，保留选中终态。'
    input_mode='激活标签或在无障碍版使用键盘改变单选项。没有拖拽跟随、释放速度或惯性。'
    def clock(**durations):
        return dict(duration_ms=durations,delay_ms=None,easing={'type':'cubic-bezier','parameters':CURVE},
            spring=None,repeat='状态改变时过渡一次，无循环',delay_note='没有显式 delay。时长为完整行程，未承诺中断后的剩余时间。')
    interpretation='分析：曲线前段斜率较大，接近终点时变缓，短时间内给出明确方向。上游未声明曲线选择动机。'
    animation(p,'primary-glide','主滑块平移与 Free 文字变色','selection-indicator',
        [markup,wrapper,content,outer,free,mode,css('translateX(100%)'),notes,reconstruction,reduce],
        effect='选中 Premium 时，主滑块向右移动自身宽度，Free 文字先变灰。返回时反向移动。',
        trigger='mode 切换，version 单独切换不触发主位移。',
        start=dict(mode='free',translate_x_self_pct=0,free_color='#EFEFEF'),
        end=dict(mode='premium',translate_x_self_pct=100,free_color='#acacac',accessible_free_color='#666'),
        timing=clock(slider=500,free_text=100),
        properties=dict(width_content_pct=50,height_content_pct=100,translate_x_self_pct=[0,100],color_track='Free',provenance={'width':'D','duration.slider':'R','duration.free_text':'O','end_x':'O'}),
        sequence=[{'ms':0,'event':'mode 生效，三个视觉轨道同时启动'},{'ms':100,'event':'Free 颜色完成'},{'ms':300,'event':'Premium 标题退场结束'},{'ms':500,'event':'主底块与周期行到位'}],
        mechanism='普通流滑块的宽度取外轨内容区一半。分析公式为 x(t) = 半轨宽 × B(t / 500ms)，B 为按时间求值的 CSS 贝塞尔缓动。颜色在 100ms 内完成，标题及子菜单同时受同一 checked 驱动。'+interpretation+'\n\n迁移到 Compose 或 RN 时用测得的内容宽度扣除内边距后再折半，保留一个指示器，在绘制层平移。滑块参考系和上层文字参考系有细微差别。',
        interrupt='不卸载滑块，CSS 从当前视觉状态改向，无 JS 结束队列。快速反向可能缩短实际行程。不要根据滑块位置推断下一次点击会命中谁。',
        gesture=input_mode,accessibility=access,
        performance='固定尺寸的 transform 通常无需逐帧排版，文字变色可能重绘。同一时段子菜单仍在改布局，不能据此断言整个控件仅走合成线程。测量时分别隔离这两组属性。',
        use='等分的少量互斥选项，轨道宽度在切换中稳定。',avoid='不等宽、多行及需要真实页面导航语义的场景。')
    animation(p,'submenu-expand','计费子菜单原位展开与标题退场','nested-reveal',
        [label,menu,dot,inner,mode,css('translateY(10px)'),css('gap: 0;'),css('.dot { width: 0'),notes,reconstruction,hide,focus,reduce,rapid],
        effect='Premium 标题向下缩小并淡出，紧凑预览扩成可选的月付与年付，分隔点消失，浅色次滑块出现。',
        trigger='mode 从 Free 到 Premium，反向切换收起。周期选择不重建子树。',
        start=dict(menu_top_pct=66,menu_left_pct=50,menu_translate_pct=[-50,-50],menu_scale=0.6,gap_px=8,dot_width_px=4,title_z=200,inner_opacity=0),
        end=dict(menu_top_pct=0,menu_left_pct=0,menu_translate_pct=[0,0],menu_scale=1,gap_px=0,dot_width_px=0,dot_opacity=0,title_z=1,title_y_px=10,title_scale=0.7,title_opacity=0,inner_opacity=1),
        timing=clock(title=300,menu=500,dot=500,inner_opacity=500),
        properties=dict(menu_z=150,title_z=[200,1],title_opacity=[1,0],menu_scale=[0.6,1],
            provenance={'title':'O','menu_origin_geometry':'O/D','gap_end':'D','gap_start / dot / visibility / menu_duration':'R','title_initial_opacity / end_scale':'computed identity'}),
        sequence=[{'ms':0,'event':'主选项改变，标题、预览、分隔点和底块并行'},{'ms':300,'event':'标题透明，z-index 为 1'},{'ms':500,'event':'菜单占满右半，gap 与点宽归零'}],
        mechanism='菜单定位点由右半区的 (50%,66%) 回到左上，负半幅平移消失，缩放回到单位矩阵。标题另用 300ms 轨道。圆点的宽度与两侧 gap 同步缩小，释放空间给两个标签。'+interpretation+'\n\n层叠交接也在插值。收起时标题的 z-index 从 1 向 200 变化，菜单固定为 150。终态看似正确仍可能在途中收到错误输入。迁移时可在固定容器内保持两层，选择状态立即决定谁可点击，另用变换通道处理绘制。不要让标题退场回调负责提交计费状态。',
        interrupt='无显式防抖或取消任务。Chromium 暂停收起到 25ms 时，在右半中心左偏 25px 点击，参考版从 Free + 年付变为 Free + 月付。实测时刻和位置不可扩展成通用阈值。独立示例按 checked 直接切换 pointer-events。',
        gesture=input_mode,accessibility=access+' 收起时次组输入 display:none，标签仍留在绘制树内。Premium 焦点环放在常驻父容器。',
        performance='top、left、gap 与点宽可能让主线程重新布局，文字、透明度与 z-index 也可能重绘或重排图层。优先限制作用区域。低性能设备可固定两列布局，只动画缩放和透明度，但这会改变间距轨迹。无逐帧 JS 或需要清理的定时器。',
        use='一项带有强依赖的二级选择，展开后仍能容纳两个短标签。',avoid='长文案、任意层级菜单，或必须在任一帧严格命中但未隔离点击权限的页面。')
    animation(p,'billing-glide','月付与年付次滑块切换','nested-indicator',
        [menu,inner,css('.monthly, .annual {'),period,yearly,endpoint,mode,notes,reconstruction,reduce],
        effect='月付切到年付时浅色底块沿右半区横移，选中文字变黑，另一项转灰。主滑块保持不动。',
        trigger='version 改为 annual 或 monthly。次底块位置选择器独立于 mode，文字强调还要求 Premium。',
        start=dict(mode='premium',version='monthly',left_pct=2,monthly='#000',annual='#b8b8b8'),
        end=dict(mode='premium',version='annual',left_pct=50,monthly='#b8b8b8',annual='#000'),
        timing=clock(left=500,selected_text=500,unselected_text=500),
        properties=dict(width_pct=48,height_pct=80,top_pct=10,left_pct=[2,50],movement_property='left',
            provenance={'size / movement_property':'D','offsets / motion_duration / annual_rule':'R','selected_monthly_duration':'O'}),
        sequence=[{'ms':0,'event':'checked 改变，left 与两种文字颜色同启'},{'ms':500,'event':'浅色块到目标端点，文字完成换色'}],
        mechanism='设菜单宽为 M，沿月付到年付的完整轨道 left(t) = M × (0.02 + 0.48 × B(t / 500ms))。B 为贝塞尔按时间求值的进度。首尾外边距均为 2% M。'+interpretation+'\n\n若改用绘制层平移，起点保留 2% M，再移动 48% M。只在滑块恰为 48% M 时，这段行程等于自身宽度。该换算是迁移推导，上游实际修改 left。选中文字轨道与底块同时开始。',
        interrupt='保留同一节点，切回时重新定向。收起只改变可见性，位置和 version 仍可保留。快速重开遇到旧标签时，版本可能在主项仍为 Free 时被意外改变。',
        gesture=input_mode,accessibility=access+' Tab 先进入当前已选周期。只更新视觉焦点，不能让装饰滑块成为第三个 tab stop。',
        performance='绝对定位元素的 left 插值可能触发布局与重绘，影响范围需要在目标浏览器分析。避免在每帧读取几何并同步写样式。迁移到 transform 后单独测试缩放中端点与裁切；未实测 GPU 或帧率。',
        use='等宽单行二选一、记住上次选择的分段控件。',avoid='拖拽跟随、RTL 未重新定义方向的布局、动态不等宽标签。')

    for slug,spec in [*p['components'],*((k,s) for k,s,_ in p['animations'])]:
        spec.update(runtime_verified=True,verification=['source-verified','runtime-verified'],
            runtime_scope=SCOPE,runtime_evidence=BASE+'references/browser-probe.json',
            runtime_result='partial-with-known-hit-test-risk',
            keywords=['分段选择','选项切换','双层','计费','radio','segmented control','pricing','billing','toggle','selector','keyboard','reduced motion'])
        if 'confidence' in spec:
            spec['confidence']['runtime_effect']='limited Chromium samples; see runtime_scope'
            spec['timing']['evidence']='时间值来自仓库 CSS，provenance 对视频可见值与还原值另作区分。'
            spec['related_resources']=[C+'plan-switcher',C+'billing-menu',E,R]+[A+k for k in MODES if k!=slug]
            spec['example_paths']=[BASE+DEMO+'switcher.html']
            spec['provenance_key']=ORIGINS
            spec['sources'].append(ref(PRO,'color: #666'))
        else:
            spec['example_paths']=[BASE+DEMO+'switcher.html']
    dump(BASE+'references/acquisition.json',dict(repository=REPO,branch='main',commit=SHA,commit_date='2026-09-22T04:16:59Z',
        snapshot_path=p['root'].relative_to(ROOT.parent).as_posix(),archive_sha256='97d31c26d9685e64fc7ea8fff0396f2c26695376d1156882feb1e77e044ff1ab',
        archive_url='https://codeload.github.com/zhoulinhua0-star/'+PID+'/zip/'+SHA,
        acquisition='GitHub codeload ZIP, immutable commit. All 16 blobs checked against recursive Git tree.',
        tree='07275e04ef56951972931dba0697acd54cb943f1',
        binary_sha256={REF+'verified-states.png':hashlib.sha256((p['root']/REF/'verified-states.png').read_bytes()).hexdigest()}))
    return p

def add_tokens(p):
    """Bind every named reading to the exact line, even for repeated CSS declarations."""
    def record(line,tag,name,value,unit,use,literal=None):
        path=PRO if tag=='P' else CSS
        data=text_file(p['root'],path).splitlines()
        expected=literal if literal is not None else str(value)+(unit if unit in ('px','%') else '')
        assert expected in data[line-1], (line,name,expected,data[line-1])
        # Show the actual CSS rule/position to consumers, keeping the catalog alias separate.
        heading=next(row.strip().split('{')[0].strip() for row in reversed(data[:line]) if '{' in row)
        ref=source(p,path,heading+' @ L'+str(line)+' ('+name+')',data[line-1])
        ref.update(line=line,url=f'{REPO}/blob/{SHA}/{path}#L{line}')
        token(p,name,value,unit,use,ref,'light')
        p['tokens'][-1].update(video_provenance=tag,provenance_note=ORIGINS[tag],
            variant='accessible override' if tag=='P' else 'canonical base',
            name_origin='analytical-summary',definition_scope=path)
    for row in [
        (8,'A','page.canvas','#fff','color','页面背景'),
        (8,'A','font.weight',700,'weight','演示文本字重'),
        (8,'A','font.size',16,'px','演示文本基准'),
        (8,'A','font.family','Arial, sans-serif','font-family','演示后备字体'),
        (16,'O','page.min-height',100,'vh','页面纵向居中基准'),
        (22,'O','track.width',395,'px','声明宽度'),
        (23,'O','track.height',52,'px','外框高度'),
        (24,'O','track.padding',3,'px','普通流滑块内缩'),
        (25,'O','track.surface','#FAFAFA','color','浅色外轨'),
        (26,'O','track.radius',999,'px','胶囊圆角'),
        (27,'O','track.border',1.5,'px','边框声明，实际绘制与设备像素相关'),
        (27,'O','track.stroke','#e4e4e4','color','实线描边'),
        (29,'O','track.shadow.near',[0,6,12,0,0.1],'px/alpha','x,y,blur,spread,alpha；黑色，spread 省略记 0','0 6px 12px'),
        (30,'O','track.shadow.mid',[0,20,40,-5,0.08],'px/alpha','黑色投影 x,y,blur,spread,alpha','0 20px 40px -5px'),
        (31,'O','track.shadow.far',[0,20,60,-10,0.06],'px/alpha','黑色投影 x,y,blur,spread,alpha','0 20px 60px -10px'),
        (36,'O','content.z',100,'z-index','文字与预览所在层'),
        (53,'O','free.active','#EFEFEF','color','Free 选中文字'),
        (54,'O','motion.free',100,'ms','Free 变色','0.1s'),
        (54,'O','motion.curve',CURVE,'cubic-bezier','控制点 x1,y1,x2,y2','0.34, 0.96, 0.6, 0.99'),
        (62,'O','premium.inactive','#acacac','color','参考版未激活方案和预览'),
        (67,'O','premium.z.closed',200,'z-index','覆盖折叠预览'),
        (71,'O','premium.padding-top',8,'px','父标签顶部内距'),
        (74,'O','motion.title',300,'ms','父标签退场','0.3s'),
        (80,'O','menu.z',150,'z-index','周期层叠顺序'),
        (86,'O','menu.top',66,'%','收起定位点，基于右侧区域高度'),
        (87,'O','menu.left',50,'%','收起定位点，基于右侧区域宽度'),
        (88,'D','menu.scale',0.6,'ratio','收起时整组缩放'),
        (90,'R','menu.gap',8,'px','收起时项目间距'),
        (91,'R','motion.expand',500,'ms','预览的几何展开','0.5s'),
        (109,'R','dot.width',4,'px','分隔点收起态宽度'),
        (111,'R','motion.dot',500,'ms','分隔点消失','0.5s'),
        (117,'D','billing.width',48,'%','次滑块宽度'),
        (118,'D','billing.height',80,'%','次滑块高度'),
        (120,'R','billing.month-left',2,'%','月付左端点'),
        (121,'R','billing.top',10,'%','纵向居中'),
        (123,'R','billing.surface','#FAFAFA','color','次滑块填充'),
        (125,'R','motion.billing',500,'ms','次滑块 left 与透明度','0.5s'),
        (133,'D','primary.width',50,'%','主滑块占普通流内容宽度'),
        (137,'R','primary.surface','#000','color','主滑块填充'),
        (139,'R','motion.primary',500,'ms','主滑块平移','0.5s'),
        (149,'O','premium.z.open',1,'z-index','允许次组访问的终态层级'),
        (151,'O','premium.exit-y',10,'px','父标题下移'),
        (151,'O','premium.exit-scale',0.7,'ratio','父标题缩小'),
        (159,'O','billing.inactive','#b8b8b8','color','展开后未选周期'),
        (165,'O','primary.travel',100,'%','相对滑块自身宽度的位移'),
        (170,'O','motion.monthly-text',500,'ms','月付选中文字','0.5s'),
        (171,'O','billing.selected','#000','color','月付选中，年付对称值由上游补足'),
        (181,'R','billing.year-left',50,'%','年付左端点'),
        (9,'P','responsive.width','min(395px, calc(100vw - 32px))','CSS expression','无障碍版视口上限'),
        (31,'P','accessible.inactive','#666','color','浅底非活动文字覆盖'),
        (39,'P','focus.color','#1769d2','color','键盘焦点'),
        (39,'P','focus.width',3,'px','轮廓宽度'),
        (40,'P','focus.offset',3,'px','轮廓偏移'),
        (47,'P','motion.reduce','none','transition','减弱动态时移除 transition'),
    ]:
        record(*row)
