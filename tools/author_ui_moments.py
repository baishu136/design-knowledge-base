"""Pinned-source research data for UI Moments (guanmo-ai/ui-moments). Read-only analysis."""
from build import project, doc, token, source, dump, component, animation

PID = 'ui-moments'
SHA = 'a82d4693aa965034e676f0abf3bd4fcbdac8243c'
REPO = 'https://github.com/guanmo-ai/ui-moments'
BASE = 'projects/ui-moments/'
SCAN_DATE = '2026-12-26'
LICENSE = 'MIT (original controls, loaders, site & tooling; third-party vendor packages & Geist OFL-1.1 fonts excluded)'


def build_project():
    p = project(
        PID,
        'source-repositories/ui-moments-' + SHA[:12],
        REPO,
        SHA,
        '0.1.0',
        ['Web'],
        ['HTML', 'CSS', 'Vanilla ES Modules', 'Web Animations API', 'CSS Container Queries', 'Shadow DOM', 'View Transitions API'],
        '无彩极简交互 UI 与动效图鉴：由观默（Guanmo）维护，原创核心含 36 款零依赖触觉控件、18 款参数化纯 CSS 加载器与共享解析阻尼弹簧/手势容错引擎；另附 Fluent UI 与 Meta Astryx 第三方集成示例（不归入原创设计语言）。',
        dict(
            originals=['gallery/originals'],
            loaders=['gallery/loaders'],
            shell=['assets', 'index.html'],
            tooling=['tools'],
            third_party_examples=['gallery/fluent-ui', 'gallery/astryx'],
        ),
    )
    p.update(
        license=LICENSE,
        analysis_date=SCAN_DATE,
        legal=(
            'UI Moments 原创控件（36 款）、原创加载动效（18 款）、站点外壳与构建脚本采用 MIT 许可（Copyright (c) 2026 guanmo-ai / 观默），'
            '为本轮研究与规格提炼主体，复用须保留版权与许可全文。'
            '仓库内随附资产须严格区分第三方许可边界：'
            '① Geist / Geist Mono 字体文件采用 SIL OFL 1.1（Copyright 2024 The Geist Project Authors），不得并入 MIT；'
            '② gallery/astryx/（含 vendor/）为 Meta Astryx & StyleX 集成示例（MIT，Copyright (c) 2026 Meta Platforms, Inc.）；'
            '③ gallery/fluent-ui/ 为 Fluent UI React 集成示例（MIT，Copyright (c) Microsoft Corporation，另受 Fluent 资产条款约束）；'
            '④ CODE_OF_CONDUCT.md 采用 CC BY 4.0。本知识库不收录也不混合第三方组件库示例的原始规则。'
        ),
        scan_extensions=['.html', '.css', '.js', '.mjs', '.jsx', '.ts', '.tsx', '.json', '.md'],
        extra_patterns={
            'ui-moments-motion': r'springValue|rubberBand|bindDrag|startViewTransition|\.animate\(|@keyframes|cubic-bezier|prefers-reduced-motion|getAnimations|container-type'
        },
        omit_source_text=True,
        initial_review=dict(
            branch='main',
            commit=SHA,
            commit_date='2026-11-28T07:19:58Z',
            verified_blobs=148,
            archive_sha256='f92e0f67a209dbce0e81112b4aee08269fd1deac4dacaf2116cc38db4472d1ac',
            notes='首次建档即以固定提交按 Git 树校验全部 148 个文件，精选观默原创 6 组件与 8 组动效。',
        ),
        metadata=dict(
            name='UI Moments',
            version_source='package.json',
            priority_modules=[
                'gallery/originals/interaction.mjs',
                'gallery/originals/interaction.css',
                'gallery/originals/index.html',
                'gallery/originals/visual.html',
                'gallery/originals/gestures.html',
                'gallery/originals/actions.html',
                'gallery/originals/inputs.html',
                'gallery/loaders/originals.mjs',
            ],
            not_portable=[
                'gallery/fluent-ui/（51 项）与 gallery/astryx/（220 项）为第三方框架示例，不属于 UI Moments 原创设计语言或零依赖实现',
                'Geist / Geist Mono 字体为 SIL OFL 1.1 独立许可，不可直接按 MIT 再分发',
                '原创演示中的自动复位定时器（如 Hold to Confirm 1800ms / Swipe 1600ms）仅用于画廊循环展示，生产须替换为真实业务回调',
            ],
        ),
        boundary=(
            '全站共 325 项（主图鉴 144 精选 + 181 按需），其中原创零依赖资产为 36 款交互控件与 18 款加载器。'
            '本轮完成站点设计系统、共享手势容错与解析阻尼弹簧引擎、6 个原创组件与 8 组动效建档。'
            '上游自带完整 Playwright 套件但本轮保持严格只读未运行上游构建/测试，所有源码条目为 source-verified；本库另行独立重写离线 HTML 演示并单独验证。'
        ),
    )

    dump(
        BASE + 'references/acquisition.json',
        dict(
            repository=REPO,
            date=SCAN_DATE,
            commit=SHA,
            branch='main',
            default_branch='main',
            commit_date='2026-11-28T07:19:58Z',
            tree='1ec4ab6ddabc51d9d6d39eec1d346ca162ac785a',
            tree_truncated=False,
            archive=f'https://codeload.github.com/guanmo-ai/ui-moments/zip/{SHA}',
            bytes=806227,
            sha256='f92e0f67a209dbce0e81112b4aee08269fd1deac4dacaf2116cc38db4472d1ac',
            verified_blobs=148,
            verification='Matched all 148 extracted archive files to Git blob SHA-1 in the recursive GitHub tree. No upstream scripts run.',
        ),
    )

    ref = lambda path, symbol, needle=None: source(p, path, symbol, needle)

    # Core shell & shared engine refs
    r_credits = ref('CREDITS.md', 'original work attribution', '| UI Moments 原创控件')
    r_lic = ref('LICENSE', 'MIT License', 'Copyright (c) 2026 guanmo-ai')
    r_site_dark = ref('assets/site.css', ':root dark palette', 'color-scheme:dark;--c-bg:#0b0b0c;')
    r_site_fg = ref('assets/site.css', ':root dark text', '--c-fg:#fafafa;--c-fg-2:#c8c8cd;--c-fg-3:#96969d;--c-fg-4:rgb(250 250 250 / .24);')
    r_site_line = ref('assets/site.css', ':root dark lines', '--c-line:rgb(250 250 250 / .09);--c-line-2:rgb(250 250 250 / .2);--c-scrim:rgb(11 11 12 / .82);--c-glow:rgb(250 250 250 / .05);')
    r_site_light = ref('assets/site.css', ':root light palette', ':root[data-theme="light"]{color-scheme:light;--c-bg:#fafafa;')
    r_site_sans = ref('assets/site.css', '--f-sans', '--f-sans:Geist,')
    r_site_mono = ref('assets/site.css', '--f-mono', "--f-mono:'Geist Mono',")
    r_site_layout = ref('assets/site.css', 'layout tokens', '--gutter:clamp(16px,5vw,76px);--container:1440px;--nav-h:60px;')
    r_site_radius = ref('assets/site.css', 'radius tokens', '--r-sm:10px;--r-md:16px;--r-lg:24px;--r-pill:999px;')
    r_site_ease = ref('assets/site.css', 'motion tokens', '--ease:cubic-bezier(.16,1,.3,1);--d-fast:.2s;--d-slow:.7s;')
    r_site_glass = ref('assets/site.css', '.top.scrolled glass', '.top.scrolled{background:var(--c-scrim);backdrop-filter:blur(18px) saturate(1.5);')
    r_site_rm = ref('assets/site.css', 'reduced motion global', '@media(prefers-reduced-motion:reduce){*,*::before,*::after{scroll-behavior:auto!important;transition:none!important}}')
    r_site_vt = ref('assets/site.css', 'theme view-transition', '::view-transition-old(root),::view-transition-new(root){animation-duration:.32s;animation-timing-function:cubic-bezier(.4,0,.2,1)}')
    r_font_g = ref('assets/site.css', '@font-face Geist', '@font-face{font-family:Geist;')
    r_font_gm = ref('assets/site.css', '@font-face Geist Mono', "@font-face{font-family:'Geist Mono';")

    r_gal_noblur = ref('assets/gallery.css', 'gallery disable backdrop blur', '.gallery-page .top.scrolled {')
    r_gal_h1 = ref('assets/gallery.css', 'hero h1 tracking', '.gallery-page .hero h1 { font-size: clamp(28px, 3.6vw, 48px); letter-spacing: -.045em; line-height: 1.12; }')
    r_gal_gap = ref('assets/gallery.css', 'grid card gap', '--card-gap: clamp(12px, 1.3vw, 20px);')
    r_gal_cols = ref('assets/gallery.css', '.ui-grid 5-col', '--columns: 5;')
    r_gal_contain = ref('assets/gallery.css', '.ui-item containment', 'contain: layout paint;')
    r_gal_shadow = ref('assets/gallery.css', '.ui-item hover shadow', '.ui-item:focus-within, .ui-item:hover { border-color: var(--c-line-2); box-shadow: 0 14px 34px -18px rgb(0 0 0 / .55); }')
    r_gal_mask = ref('assets/gallery.css', '.ui-card-light mask border', 'mask-composite: exclude;')
    r_gal_aspect = ref('assets/gallery.css', '.ui-stage aspect', 'aspect-ratio: 1.55;')
    r_gal_bp1080 = ref('assets/gallery.css', 'breakpoint 1080px', '@media (max-width: 1080px) {')
    r_gal_bp560 = ref('assets/gallery.css', 'breakpoint 560px', '@media (max-width: 560px) {')
    r_gal_coarse = ref('assets/gallery.css', 'coarse pointer target', '@media (pointer: coarse) {')

    r_icon = ref('assets/icon.svg', 'favicon 2x2 grid mark', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">')
    r_site_vtjs = ref('assets/site.mjs', 'startViewTransition', 'if(document.startViewTransition&&!reducedMotion.matches)document.startViewTransition(switchTheme);')
    r_site_cat = ref('assets/site.mjs', 'setupCategoryMarker', 'function setupCategoryMarker(categories,reducedMotion){')
    r_site_load = ref('assets/site.mjs', 'showLoadingAccent', 'export function showLoadingAccent(element){')
    r_embed = ref('assets/embed.js', 'embed protocol init', "if(params.get('embed')!=='ui')return;")
    r_ocards = ref('assets/original-cards.mjs', 'ui-original-card element', "customElements.define('ui-original-card', OriginalCard);")
    r_cat_init = ref('assets/catalog.mjs', 'initialCardCount', 'export const initialCardCount = 24;')
    r_gal_conc = ref('assets/gallery.mjs', 'concurrentFrameLimit', 'const concurrentFrameLimit=5;')
    r_gal_fast = ref('assets/gallery.mjs', 'fast scroll pause', 'const fast=Math.abs(y-lastScrollY)/elapsed>.8;')
    r_b_stand = ref('tools/build-standalone.mjs', 'standalone targets', 'const samples = [')
    r_b_batch = ref('tools/build-original-cards.mjs', '3 card batches', "const batches = [['cards-first', first], ['cards-wide', wide], ['cards-later', regular]];")

    # Shared interaction physics & CSS
    INT_JS = 'gallery/originals/interaction.mjs'
    INT_CSS = 'gallery/originals/interaction.css'
    r_rb = ref(INT_JS, 'rubberBand', 'export function rubberBand(value, min, max, limit = 28) {')
    r_sp = ref(INT_JS, 'springValue', 'export function springValue(initial, paint, motionEnabled) {')
    r_sp_cut = ref(INT_JS, 'springValue cutoff', 'if (!motionEnabled() || time >= .48) return set(target);')
    r_sp_dec = ref(INT_JS, 'springValue decay', 'const decay = Math.exp(-15 * time);')
    r_sp_frq = ref(INT_JS, 'springValue freq', 'const cos = Math.cos(13 * time), sin = Math.sin(13 * time);')
    r_vib = ref(INT_JS, 'vibrateOnTouch', 'export function vibrateOnTouch(event) {')
    r_drag = ref(INT_JS, 'bindDrag', 'export function bindDrag(handle, {start, move, end, horizontal = false, native = false}) {')
    r_slop = ref(INT_JS, 'horizontal 7px threshold', 'if (x < 7 || x <= y) return;')
    r_vel = ref(INT_JS, '100ms velocity window', 'while (samples.length > 2 && point.time - samples[1].time >= 100) samples.shift();')
    r_rec = ref(INT_JS, 'recovery listeners', "for (const type of ['contextmenu', 'blur', 'pagehide']) {")
    r_p_dur = ref(INT_CSS, '--press-duration', '--press-duration: 45ms;')
    r_p_ease = ref(INT_CSS, '--press-ease', '--press-ease: cubic-bezier(.2,.8,.2,1);')
    r_r_ease = ref(INT_CSS, '--return-ease', '--return-ease: cubic-bezier(.2,.9,.34,1.16);')
    r_foc_css = ref(INT_CSS, 'focus-visible ring', '.stage :where(button, label[for], [role=slider], [tabindex="0"]):focus-visible {')

    # Originals HTML refs
    O_IDX = 'gallery/originals/index.html'
    O_VIS = 'gallery/originals/visual.html'
    O_GES = 'gallery/originals/gestures.html'
    O_ACT = 'gallery/originals/actions.html'
    O_INP = 'gallery/originals/inputs.html'
    O_CLR = 'gallery/originals/color.html'
    L_ORI = 'gallery/loaders/originals.mjs'
    L_PRV = 'gallery/loaders/preview.mjs'
    L_EDT = 'gallery/loaders/editor.mjs'

    r_mono_note = ref(O_IDX, 'monochrome tokens', '/* Monochrome tokens. Only the Color set adds hues of its own. */')
    r_ori_dark = ref(O_IDX, 'originals dark palette', ':root[data-theme="dark"] {')
    r_ori_shl = ref(O_IDX, 'originals light shadow', '--shadow: 0 1px 2px rgb(0 0 0 / .1), 0 6px 18px rgb(0 0 0 / .07);')
    r_ori_shd = ref(O_IDX, 'originals dark shadow', '--shadow: 0 1px 2px rgb(0 0 0 / .5), 0 8px 24px rgb(0 0 0 / .35);')
    r_ori_spr = ref(O_IDX, 'originals --spring', '--spring: cubic-bezier(.3, 1.45, .5, 1);')
    r_ori_cq = ref(O_IDX, 'stage container query', 'container-type: size;')
    r_ori_cqb = ref(O_IDX, 'widget scale breakpoints', '@container (max-height: 160px) { .widget { scale: .82; } }')

    r_clr_l = ref(O_CLR, 'color light hues', ':root { --glow: #f2b33d; --sun: #e09a2b; --moon: #6b74c9; }')
    r_clr_d = ref(O_CLR, 'color dark hues', ':root[data-theme="dark"] { --glow: #ffd27a; --sun: #ffc46b; --moon: #bcc4ff; }')
    r_clr_ok = ref(O_CLR, 'hue orbit oklch', 'background: oklch(.72 .15 var(--h));')

    # Component & animation specific refs
    ink_css = ref(O_IDX, 'ink-switch CSS', '/* standalone:ink-switch-style */')
    ink_tr = ref(O_IDX, 'ink-knob transition', 'transition: translate .52s var(--spring);')
    ink_html = ref(O_IDX, 'ink-switch HTML', '<section class="sample" id="ink-switch" aria-labelledby="ink-title">')
    ink_js = ref(O_IDX, 'ink-switch JS', '/* standalone:ink-switch-script */')

    dial_css = ref(O_IDX, 'detent-dial CSS', '/* standalone:detent-dial-style */')
    dial_html = ref(O_IDX, 'detent-dial HTML', '<section class="sample" id="detent-dial" aria-labelledby="dial-title">')
    dial_js = ref(O_IDX, 'detent-dial JS', '/* standalone:detent-dial-script */')
    dial_math = ref(O_IDX, 'detent dial math', 'const min = 0, max = 10, sweep = 135, step = sweep * 2 / max;')
    dial_comp = ref(O_IDX, 'detent compliance', 'const turn = pointerTurn !== undefined && motionEnabled() ? detent + (pointerTurn - detent) * .32 : detent;')

    hold_css = ref(O_IDX, 'hold-confirm CSS', '/* Hold to Confirm */')
    hold_morph = ref(O_IDX, 'hold morph transition', 'transition: width .55s var(--spring), scale .25s var(--spring), background .3s, color .3s;')
    hold_chk = ref(O_IDX, 'hold check stroke', 'stroke-dasharray: 24; stroke-dashoffset: 24; transition: stroke-dashoffset .4s var(--ease) .2s;')
    hold_html = ref(O_IDX, 'hold-confirm HTML', '<section class="sample" id="hold-confirm" aria-labelledby="hold-title">')
    hold_js = ref(O_IDX, 'hold-confirm JS', '/* ---------- Hold to Confirm ---------- */')
    hold_dur = ref(O_IDX, 'hold duration', 'const duration = 1100;')
    hold_trm = ref(O_IDX, 'hold tremble', '], { duration: 110, iterations: Infinity, delay: duration * .55 });')

    odo_css = ref(O_IDX, 'odometer-stepper CSS', '/* Odometer Stepper */')
    odo_html = ref(O_IDX, 'odometer-stepper HTML', '<section class="sample" id="odometer-stepper" aria-labelledby="stepper-title">')
    odo_js = ref(O_IDX, 'odometer-stepper JS', '/* ---------- Odometer Stepper ---------- */')
    odo_roll = ref(O_IDX, 'odometer roll WAAPI', "duration: 420, easing: 'cubic-bezier(.25,1.35,.45,1)',")
    odo_acc = ref(O_IDX, 'odometer accelerate', 'interval = Math.max(45, interval * .86);')

    notch_css = ref(O_INP, 'notch-slider CSS', '/* Notch Slider */')
    notch_html = ref(O_INP, 'notch-slider HTML', '<section class="sample" id="notch-slider" aria-labelledby="notch-title">')
    notch_js = ref(O_INP, 'notch-slider JS', '/* ---------- Notch Slider ---------- */')
    notch_nat = ref(O_INP, 'bindDrag native mode', 'native: true,')

    rad_css = ref(O_GES, 'radial-menu CSS', '/* Radial Menu */')
    rad_html = ref(O_GES, 'radial-menu HTML', '<section class="sample" id="radial-menu" aria-labelledby="radial-title">')
    rad_js = ref(O_GES, 'radial-menu JS', '/* ---------- Radial Menu: actions fan out along an arc ---------- */')
    rad_arc = ref(O_GES, 'radial arc geometry', 'const angle = (200 + index * 46.7) * Math.PI / 180;')

    jel_css = ref(O_VIS, 'jelly-pad CSS', '/* standalone:jelly-pad-style */')
    jel_str = ref(O_VIS, 'jelly stretch formula', 'const stretch = motionEnabled() ? Math.min(.18, Math.hypot(x, y) / 280) : 0;')
    jel_rb = ref(O_VIS, 'jelly rubberBand 18', 'return rubberBand(value / scale - origin[axis], -limit, limit, 18);')
    jel_vel = ref(O_VIS, 'jelly velocity spring', 'position.to([0, 0], [vx / scale * .35, vy / scale * .35]);')

    swp_css = ref(O_GES, 'swipe-confirm CSS', '/* Swipe to Confirm */')
    swp_mag = ref(O_GES, 'swipe magnetic snap', 'position.set([rubberBand(x > snap && x < extent ? snap + Math.sqrt((x - snap) / 12) * 12 : x, 0, extent, 20)]);')
    swp_vel = ref(O_GES, 'swipe velocity commit', 'if (released && (x >= max() * .88 || (x > max() * .32 && velocity > 450 && x + velocity * .12 >= max()))) {')
    swp_pop = ref(O_GES, 'swipe completion pop', "{duration: 260, easing: 'cubic-bezier(.2,.9,.34,1.16)'},")

    lik_css = ref(O_ACT, 'like-burst CSS', '/* Like Burst */')
    lik_js = ref(O_ACT, 'like-burst JS', '/* ---------- Like Burst ---------- */')
    lik_roll = ref(O_ACT, 'count roll timing', "const roll = { duration: 380, easing: 'cubic-bezier(.2,.9,.3,1.12)' };")
    lik_spk = ref(O_ACT, 'ring + sparks WAAPI', "], { duration: 560, delay: 60, easing: 'cubic-bezier(.15,.75,.3,1)' });")

    pfd_def = ref(L_ORI, 'paper-fold definition', "key: 'paper-fold',")
    pfd_dfl = ref(L_ORI, 'paper-fold defaults', "defaults: {size: 86, color: '#a44333', speed: 2.4},")
    pfd_ani = ref(L_ORI, 'paper-fold animation', 'animation: um-open-leaf var(--period) cubic-bezier(.58,.03,.24,.99) var(--delay) infinite;')
    pfd_prv = ref(L_PRV, 'Shadow DOM play/pause', 'export function setPreviewPlaying(preview,playing){')
    pfd_edt = ref(L_EDT, 'parametric ranges', "size:{label:'Size',min:16,max:160,step:1,suffix:' px'},")

    # Design language docs
    doc(
        p,
        'design-language/overview.md',
        '''UI Moments 采用“极简无彩画廊（Monochrome-first）+ 触觉微交互原语”设计哲学。除 `gallery/originals/color.html` 的 3 个色彩控件与部分加载器默认色外，站点外壳与 33 款原创控件均维持黑/白/中性灰单色层次，将注意力聚焦于物理阻尼、手势因果与微状态反馈。

核心双轨原则：
1. **克制而一致的物理底座**：全站原创控件共享解析阻尼弹簧（`springValue`，衰减率 15、角频率 13、0.48s 强制落位）与双曲渐近橡皮筋（`rubberBand`，系数 0.35），帧率无关且不会无限晃动。
2. **原生语义优先**：表单类控件直接渐进增强原生 `<input>`，其余控件配齐 `role`、`aria-*`、完整键盘导航、`inert` 收起保护与 `prefers-reduced-motion` 降级。

**分析**：复现时可保留其物理公式、状态机与容错手势模型，配色完全按宿主品牌语义重配；站内 Fluent UI 与 Meta Astryx 目录属第三方集成示例，不纳入本原创设计语言。''',
        [r_mono_note, r_site_dark, r_sp, r_credits, r_lic],
    )
    doc(
        p,
        'design-language/colors.md',
        '''源码存在**双默认极性**，迁移时切勿混淆：
- **站点画廊外壳（`assets/site.css`）**：默认深色（`#0b0b0c` 背景、`#161618` 舞台、`#fafafa` 主前景、`#c8c8cd`/`#96969d` 次弱文字、`9%`/`20%` 发丝线），通过 `:root[data-theme="light"]` 切换浅色（`#fafafa` 底、`#f2f2f3` 舞台、`#18181b` 前景）。
- **原创控件独立页（`gallery/originals/*.html`）**：`:root` 默认浅色（`--page:#fafafa`、`--surface:#f2f2f3`、`--raised:#fff`、`--ink:#18181b`），经 `:root[data-theme="dark"]` 切暗色，嵌入态由 `embed.js` 同步父页主题。

**单色语义映射**：`index.html`/`actions.html`/`inputs.html` 将 `--danger`、`--love`、`--ok`、`--warn` 映射为 `var(--ink)` 及其 `color-mix` 透明变体，以动效与图标而非红绿颜色区分语义。仅 `color.html` 引入暖光 `--glow`/`--sun`/`--moon` 及感知均匀 `oklch(.72 .15 var(--h))`。''',
        [r_site_dark, r_site_fg, r_site_line, r_site_light, r_ori_dark, r_clr_l, r_clr_d, r_clr_ok],
    )
    doc(
        p,
        'design-language/typography.md',
        '''站点捆绑 Vercel 可变字体 `Geist`（`100–900`）与 `Geist Mono`（`100–900`，均属 SIL OFL 1.1），设置 `font-display: swap`、`font-synthesis: none`；中文交由 `PingFang SC` / `HarmonyOS Sans SC` / `Microsoft YaHei` / `Noto Sans SC` 系统链承接。

画廊 Hero 标题 `clamp(28px, 3.6vw, 48px)` / `font-weight: 620` / `line-height: 1.12`，英文紧字距 `-.045em`，`:root:lang(zh-CN)` 特化放宽至 `-.01em` 防汉字拥挤。卡片标题 `14px/630`，等宽元信息/快捷键 `11px var(--f-mono)`。全部动态数字（旋钮、滚轮、点赞计数、评分、方案价格）强制 `font-variant-numeric: tabular-nums` 防止数值变化引起横向抖动。''',
        [r_font_g, r_font_gm, r_site_sans, r_site_mono, r_gal_h1],
    )
    doc(
        p,
        'design-language/spacing.md',
        '''外壳容器 `--container: 1440px`、`--gutter: clamp(16px,5vw,76px)`、`--nav-h: 60px`（`<=560px` 降至 `52px`），画廊卡片间隙 `clamp(12px, 1.3vw, 20px)`。圆角四级：`--r-sm: 10px`、`--r-md: 16px`、`--r-lg: 24px`、`--r-pill: 999px`。

**容器查询自适应刻度**：原创舞台 `.stage` 声明 `container-type: size; height: 220px`，`.widget` 经 5 档 `@container` 自动在 `0.66–1.35` 倍率缩放；所有拖拽脚本均以 `rect.width / offsetWidth` 换算缩放系数，确保微缩卡片或放大详情中指针位移 1:1 跟手。触控设备（`pointer: coarse`）与小屏工具栏强制 `min-height: 44px`。''',
        [r_site_layout, r_site_radius, r_gal_gap, r_ori_cq, r_ori_cqb, r_gal_coarse],
    )
    doc(
        p,
        'design-language/materials.md',
        '''- **合成隔离**：画廊卡片 `.ui-item` 声明 `contain: layout paint`，悬停提亮描边至 `--c-line-2` 并叠加轻投影（深色黑影 / 浅色冷靛偏色）。
- **审慎磨砂策略**：通用顶栏 `.top.scrolled` 使用 `backdrop-filter: blur(18px) saturate(1.5)`，但画廊页 `.gallery-page .top.scrolled` 显式关闭 `backdrop-filter: none`，源码注释直指原因：避免对滚动/运行中的实时动画预览反复背景模糊合成。
- **精细指针径向聚光边框（`.ui-card-light`）**：仅在 `(hover: hover) and (pointer: fine)` 且未开启减动时生效，通过 `padding: 1px` + `mask-composite: exclude` 仅在 1px 边框上渲染半径 100px 边缘高光。
- **原创控件层次**：用两层柔和 `--shadow` 与微弱径向内高光塑造触觉体积，避免厚重拟物纹理。''',
        [r_site_glass, r_gal_noblur, r_gal_contain, r_gal_shadow, r_gal_mask, r_ori_shl, r_ori_shd],
    )
    doc(
        p,
        'design-language/icons.md',
        '''外壳与 36 款原创控件零外部图标库，全部手写极简线框内联 SVG（`fill: none; stroke: currentColor; stroke-linecap: round; stroke-linejoin: round`）。品牌标志为 `2×2` 圆角方格网格（`assets/icon.svg`）；画廊卡片展开图标用 `13×13px` Data-URI SVG `mask` 着色避免重复挂 SVG DOM；多个原创控件采用 `stroke-dasharray` / `stroke-dashoffset` 实现笔画自绘（如长按确认对勾 24）。第三方图标库仅用于 `gallery/astryx/`，不属原创体系。''',
        [r_icon, r_site_vtjs, hold_chk],
    )
    doc(
        p,
        'design-language/layout.md',
        '''画廊主栅格桌面 5 列（`--columns: 5`），`<=1080px` 折 3 列，`<=760px` 折 2 列且工具栏取消吸顶，`<=560px` 按钮缩为 `44×44px` 图标按钮。默认舞台宽高比 `1.55`，宽预览跨 2 列并由 `fillWideRows()` 自动补位孤立列防止行尾留白。

原创独立页采用 3/2/1 列响应式栅格；带 `#id` 切换单控居中，带 `?embed=ui` 隐藏外框使舞台撑满 `100dvh` 零圆角，供画廊内嵌复用。''',
        [r_gal_cols, r_gal_aspect, r_gal_bp1080, r_gal_bp560, r_embed],
    )
    doc(
        p,
        'architecture/overview.md',
        '''四层零运行时依赖架构：
1. **原创源码层（`gallery/originals/`）**：6 份自包含演示页（36 款控件）+ `interaction.css`（33 行）+ `interaction.mjs`（129 行），静态服务直开。
2. **离线与影子节点编译层（`tools/build-standalone.mjs` / `build-original-cards.mjs`）**：按源码注释定界符抽取 3 款离线单文件 HTML，并将 36 款控件拆为 `cards-first`/`cards-wide`/`cards-later` 三批通过自定义元素 `<ui-original-card>` + Declarative Shadow DOM 直接首屏渲染，避开首屏多 iframe 开销。
3. **加载器参数化引擎（`gallery/loaders/`）**：18 款纯 CSS 加载器由 Shadow DOM 挂载，`shadowRoot.getAnimations()` 精准暂停/续播，编辑器支持实时调参与离线 HTML/JSX 导出。
4. **画廊调度层（`assets/gallery.mjs` / `catalog.mjs`）**：按玩法分类（`tap`/`drag`/`type`/`color`/`loading`/`other`），首批 24 卡，双层 `IntersectionObserver`（320px 预挂 + 入屏播），并发 iframe 上限 5。''',
        [r_embed, r_ocards, r_cat_init, r_gal_conc, r_b_stand, r_b_batch, pfd_prv, pfd_edt],
    )
    doc(
        p,
        'interactions/overview.md',
        '''`gallery/originals/interaction.mjs` 统一收口全部指针、手势与异常恢复：
- **触摸方向仲裁**：水平拖动控件在触摸时等待位移 `>= 7px` 且 `x > y` 才捕获指针，纵向优先放行页面滚动。
- **速度采样与触觉**：`100ms` 滑动窗口加权衰减采样松手速度（最小步长 `.008s`）；触屏提交调用 `navigator.vibrate?.(10)`。
- **全链路中断恢复**：用 `AbortController` 统一监听 `pointerup`/`pointercancel`/`lostpointercapture`/`contextmenu`/`blur`/`pagehide`/`visibilitychange`，杜绝拖拽卡死；按压 45ms（`--press-ease`）、回弹 `--return-ease`；精细指针悬停 `.91`、激活 `.78`。
- **双闸门减动与节流**：所有脚本检查 `motionEnabled()`（`!reducedMotion.matches && galleryActive !== 'false'`）；深浅切换走 `startViewTransition`（0.32s）；画廊滚动速度 `> 0.8 px/ms` 自动暂挂卡片动效。''',
        [r_drag, r_slop, r_vel, r_rec, r_vib, r_p_dur, r_p_ease, r_r_ease, r_foc_css, r_site_rm, r_site_vt, r_gal_fast, r_site_cat],
    )

    # 36 explicit design tokens
    tok_rows = [
        ('shell.bg', '#0b0b0c', 'hex', '站点画廊暗色主背景 --c-bg', r_site_dark, 'dark'),
        ('shell.bg2', '#111113', 'hex', '暗色卡片与弹窗底 --c-bg-2', r_site_dark, 'dark'),
        ('shell.surface', '#161618', 'hex', '暗色预览舞台表面 --c-surface', r_site_dark, 'dark'),
        ('shell.surface2', '#222225', 'hex', '暗色次级抬升表面 --c-surface-2', r_site_dark, 'dark'),
        ('shell.fg', '#fafafa', 'hex', '暗色主前景文字 --c-fg', r_site_fg, 'dark'),
        ('shell.fg2', '#c8c8cd', 'hex', '暗色次级文字 --c-fg-2', r_site_fg, 'dark'),
        ('shell.fg3', '#96969d', 'hex', '暗色弱化元信息文字 --c-fg-3', r_site_fg, 'dark'),
        ('shell.line', 'rgb(250 250 250 / .09)', 'rgba', '暗色发丝分隔线 --c-line', r_site_line, 'dark'),
        ('shell.line2', 'rgb(250 250 250 / .2)', 'rgba', '暗色悬停强调描边 --c-line-2', r_site_line, 'dark'),
        ('shell.scrim', 'rgb(11 11 12 / .82)', 'rgba', '暗色吸顶磨砂遮罩 --c-scrim', r_site_line, 'dark'),
        ('shell.bg.light', '#fafafa', 'hex', '浅色主背景 --c-bg', r_site_light, 'light'),
        ('shell.surface.light', '#f2f2f3', 'hex', '浅色舞台表面 --c-surface', r_site_light, 'light'),
        ('shell.fg.light', '#18181b', 'hex', '浅色主前景 --c-fg', r_site_light, 'light'),
        ('shell.fg3.light', '#6b6b72', 'hex', '浅色弱化文字 --c-fg-3', r_site_light, 'light'),
        ('originals.raised.light', '#fff', 'hex', '原创控件浅色抬升面 --raised', r_mono_note, 'light'),
        ('originals.raised.dark', '#232326', 'hex', '原创控件暗色抬升面 --raised', r_ori_dark, 'dark'),
        ('originals.shadow.light', '0 1px 2px rgb(0 0 0 / .1), 0 6px 18px rgb(0 0 0 / .07)', 'box-shadow', '原创控件浅色双层投影 --shadow', r_ori_shl, 'light'),
        ('originals.shadow.dark', '0 1px 2px rgb(0 0 0 / .5), 0 8px 24px rgb(0 0 0 / .35)', 'box-shadow', '原创控件暗色双层投影 --shadow', r_ori_shd, 'dark'),
        ('color.glow.light', '#f2b33d', 'hex', 'Color 合集拉绳灯浅色暖光 --glow', r_clr_l, 'light'),
        ('color.glow.dark', '#ffd27a', 'hex', 'Color 合集拉绳灯暗色暖光 --glow', r_clr_d, 'dark'),
        ('font.sans', 'Geist + system CJK sans', 'font-family', '全站无衬线主字体栈 --f-sans', r_site_sans, 'all'),
        ('font.mono', 'Geist Mono + ui-monospace', 'font-family', '全站等宽字体栈 --f-mono', r_site_mono, 'all'),
        ('layout.container', 1440, 'px', '画廊最大容器宽 --container', r_site_layout, 'all'),
        ('layout.navHeight', 60, 'px', '桌面导航栏高度 --nav-h（<=560px 为 52px）', r_site_layout, 'all'),
        ('layout.gridColumns', 5, 'count', '画廊默认栅格列数 --columns', r_gal_cols, 'all'),
        ('radius.sm', 10, 'px', '小圆角 --r-sm', r_site_radius, 'all'),
        ('radius.md', 16, 'px', '中圆角/卡片圆角 --r-md', r_site_radius, 'all'),
        ('radius.lg', 24, 'px', '大圆角/对话框圆角 --r-lg', r_site_radius, 'all'),
        ('motion.ease', [0.16, 1, 0.3, 1], 'cubic-bezier', '全站指数减速曲线 --ease', r_site_ease, 'all'),
        ('motion.spring', [0.3, 1.45, 0.5, 1], 'cubic-bezier', '原创控件过冲弹性曲线 --spring', r_ori_spr, 'all'),
        ('motion.pressDuration', 45, 'ms', '按压瞬态过渡时长 --press-duration', r_p_dur, 'all'),
        ('motion.pressEase', [0.2, 0.8, 0.2, 1], 'cubic-bezier', '按压曲线 --press-ease', r_p_ease, 'all'),
        ('motion.returnEase', [0.2, 0.9, 0.34, 1.16], 'cubic-bezier', '释放轻过冲回弹曲线 --return-ease', r_r_ease, 'all'),
        ('physics.spring', {'decay': 15, 'omega': 13, 'cutoff_s': 0.48, 'max_speed': 1100}, 'analytical-spring', '共享解析阻尼弹簧参数（帧率无关）', r_sp_dec, 'all'),
        ('physics.rubberBand', {'factor': 0.35, 'default_limit_px': 28}, 'ratio/px', '双曲渐近橡皮筋阻尼常量', r_rb, 'all'),
        ('gesture.drag', {'slop_px': 7, 'velocity_window_ms': 100, 'haptic_ms': 10}, 'px/ms', '触摸水平拖动门槛、速度滑窗与触觉反馈', r_slop, 'all'),
    ]
    for name, val, unit, use, ref_item, theme in tok_rows:
        token(p, name, val, unit, use, ref_item, theme=theme, origin='original-definition')

    # 6 representative original components
    component(
        p,
        'ink-switch',
        'Ink Switch 墨滴开关',
        [ink_css, ink_html, ink_js, ink_tr],
        use='强调触感与因果反馈的二元功能开关，支持单文件离线导出。',
        structure='<button role="switch" aria-checked> 内叠三层：.ink-fill（圆形裁剪扩散层）、.ink-splash（3 枚墨珠粒子）、.ink-knob（抬升滑块及其 ::after 泪滴墨芯）。',
        parameters='轨道 84×46px（圆角 23px）；滑块 36×36px，位移 38px（.52s var(--spring)）；墨芯 12×12px；墨层 clip-path circle(0@23px ↔ 80px@61px)；3 粒 5×5px 墨珠角 -60°/0°/+60°。',
        states='关闭（居左显墨芯）、悬停（4px 柔晕）、按下（45ms 透明度 .78）、开启（墨满轨道、滑块居右、墨芯缩为 0）、focus-visible 2px 轮廓。未设 disabled 态。',
        api='点击或键盘 Space/Enter 切换 aria-checked，主动派发冒泡 change 事件。',
        behavior='每次切换先 cancelMotions() 取消所有在途 WAAPI 再重建，高频连点即时打断；减动变更同步取消并走 CSS 瞬切。',
        migration='绑定宿主受控布尔值并补充 disabled 样式；调整轨道宽度时同步换算 23/61px 圆心、80px 半径与 38px 位移。',
        example='<button class="ink" type="button" role="switch" aria-checked="false"><span class="ink-fill"></span><span class="ink-splash"><i></i><i></i><i></i></span><span class="ink-knob"></span></button>',
        avoid='多选项切换、轨道内嵌长文案或高密度表格批量开关。',
        related=[PID + '.animation.ink-bleed-switch'],
    )
    component(
        p,
        'detent-dial',
        'Detent Dial 刻度旋钮',
        [dial_css, dial_html, dial_js, dial_math, r_drag, r_rb, r_sp],
        use='0–10 离散档位旋转滑块，结合档位吸力、越界橡皮筋与解析阻尼弹簧落位。',
        structure='140×140px .dial 内含 11 枚放射刻度 .dial-ticks、可聚焦 .dial-knob（88×88px + 4×14px 指针槽）与居中 <output class="dial-value">。',
        parameters='范围 0–10，扫角 ±135°（27°/格）；中心死区 7% 宽；越界 rubberBand 限幅 22°；拖动档位跟随柔度 0.32；拖动态 scale .96（45ms），释放 130ms。',
        states='静止、悬停（grab）、拖动（data-dragging，scale .96）、键盘聚焦（outline-offset 6px）、跨档瞬间（数字 ±7px 翻动 + 对应刻度纵弹 1.6 倍）。',
        api='role="slider" + aria-valuemin/max/now；支持圆周指针拖拽及 Arrow/PageUp(±2)/Home/End，变更派发冒泡 change 事件。',
        behavior='越过底部 90° 缺口自动锁定当前侧端点；释放后以解析阻尼弹簧吸合最近刻度，跨档触发触屏 10ms 震动。',
        migration='大跨度范围需抽稀刻度并调步长；依赖 bindDrag/rubberBand/springValue 三个纯工具函数，零框架依赖。',
        example='<div class="dial"><div class="dial-ticks"></div><div class="dial-knob" role="slider" tabindex="0" aria-valuemin="0" aria-valuemax="10" aria-valuenow="4"></div><output class="dial-value">4</output></div>',
        avoid='精确四位数输入、极矮工具栏或需同屏显示全部分档文字的场景。',
        related=[PID + '.animation.detent-spring-dial'],
    )
    component(
        p,
        'hold-confirm',
        'Hold to Confirm 长按确认',
        [hold_css, hold_html, hold_js, hold_dur, hold_trm],
        use='删除等破坏性操作的防误触按住确认按钮，结合短按礼貌提示、后半微颤预警与收缩对勾。',
        structure='.hold-wrap 包含 <button class="hold" aria-describedby>（内叠 .hold-fill 进度层、.hold-label 图标文案、.hold-check 对勾 SVG）及 <p aria-live="polite"> 提示栏。',
        parameters='胶囊 168×50px（圆角 25px），完成缩为 50×50px 正圆（.55s var(--spring)）；蓄力 1100ms，55%（605ms）后 ±0.6px/110ms 微颤；短按提示门槛 <240ms，停留 1400ms；演示复位 1800ms。',
        states='待机、按住蓄力（data-holding，scale .965）、后半预警颤动、提前松手弹簧退回、已完成（data-done 反白正圆描勾 + aria-label="Deleted"）。',
        api='支持鼠标/触摸按住及键盘按住 Space/Enter（忽略 event.repeat）；禁用 contextmenu 防长按弹出菜单；blur/visibilitychange 安全取消。',
        behavior='提前松手读取实时 getComputedStyle(fill).scale 交由 springValue 弹回 0，无跳变；减少动态仍保持 1100ms 防误触门槛。',
        migration='生产必须移除 1800ms 自动复位，改为对接真实异步提交回调并在不可逆删除后禁用按钮；高无障碍场景建议保留弹窗确认兜底。',
        example='<div class="hold-wrap"><button class="hold" type="button" aria-describedby="h-s"><span class="hold-fill"></span><span class="hold-label">Hold to delete</span><svg class="hold-check" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></button><p id="h-s" aria-live="polite"></p></div>',
        avoid='高频重复触发操作或无法维持长按的辅助输入唯一路径。',
        related=[PID + '.animation.hold-tremble-confirm'],
    )
    component(
        p,
        'odometer-stepper',
        'Odometer Stepper 滚轮步进器',
        [odo_css, odo_html, odo_js, odo_roll, odo_acc],
        use='0–99 机械里程表风格数字步进器，跨位方向一致且支持长按渐进加速与触边轻晃。',
        structure='高 54px 胶囊 .stepper 内排减号 .step、两列滚轮视窗 .reels[role="spinbutton"]（每列 .strip 含 11 格 0..9,0）及加号 .step。',
        parameters='按钮 44×44px（按压 scale .86）；数字 26px/650 tabular-nums，行高 1.5em，上下 22%/78% 渐变遮罩，前导零透明度 .28；滚动 420ms；长按首延 420ms、间隔 140ms×0.86 下限 45ms；触边轻晃 300ms ±4px。',
        states='常规、按钮按压连发（data-pressing）、边界软禁用（aria-disabled="true" 透明度 .38，仍允许点击触发触边轻晃）、聚焦态。',
        api='role="spinbutton" 支持 Arrow(±1)/PageUp/PageDown(±10)/Home/End，同步更新 aria-valuenow 与按钮 aria-disabled。',
        behavior='连发中断用 DOMMatrixReadOnly 读取在途 m42 像素无缝续接；第 11 格 0 完成瞬间静默归位第 1 格 0，9→0 与 0→9 绝不倒转。',
        migration='扩展更多位数时动态生成 .reel 列；按钮故意采用 aria-disabled 保留触边反馈，表单接入时须在事件层拦截越界提交。',
        example='<div class="stepper"><button class="step" data-step="-1">−</button><div class="reels" role="spinbutton" tabindex="0" aria-valuemin="0" aria-valuemax="99" aria-valuenow="8">...</div><button class="step" data-step="1">+</button></div>',
        avoid='浮点小数、货币大数或需直接自由键入任意数字的表单项。',
        related=[PID + '.animation.odometer-digit-roll'],
    )
    component(
        p,
        'notch-slider',
        'Notch Slider 档位滑块',
        [notch_css, notch_html, notch_js, notch_nat],
        use='基于原生 <input type="range"> 渐进增强的 5 档离散滑块（XS–XL），保留完整原生表单与读屏能力。',
        structure='210px .notch（变量 --v 驱动）叠放顶部 .notch-labels、透明覆盖轨道的原生 <input type="range" min="0" max="4"> 与纯视觉 .notch-track（含填充条、5 刻度点、弹性滑块）。',
        parameters='轨道高 34px（圆角 17px）；刻度点 4×4px；滑块默认 34×28px，拖动 [data-drag] 展宽至 44px（margin-left -5px, scale .96）；位置/填充过渡 .45s var(--spring)；当前标签上浮 -3px。',
        states='常规、拖动展宽（bindDrag native:true 仅标记状态不劫持原生输入）、原生 :focus-visible 经兄弟选择器绘制 2px 外框。',
        api='完全复用原生 range 的 value/min/max/step 与 input/change 事件；脚本仅同步 --v、data-on 与可读 aria-valuetext。',
        behavior='原生 range 承担值吸附与键盘步进，零后台物理循环；bindDrag(native:true) 补齐异常失焦后的拖动状态回收。',
        migration='N 档扩展将公式分母 4 替换为 N-1；left/width 过渡含局部重排，不宜同屏同时动画数十个实例。',
        example='<div class="notch" style="--v:2"><div class="notch-labels">...</div><input type="range" min="0" max="4" step="1" value="2"><div class="notch-track">...</div></div>',
        avoid='超过 7 档的密集标签（文字易撞车）或连续无级精细调节。',
        related=[PID + '.animation.detent-spring-dial'],
    )
    component(
        p,
        'radial-menu',
        'Radial Menu 扇形菜单',
        [rad_css, rad_html, rad_js, rad_arc],
        use='浮动主按钮沿上方圆弧错峰展开 4 个快捷动作，并用原生 inert 隔离收起态子项。',
        structure='180×130px .radial 包含 .radial-items[inert]（4 个 40×40px 圆形图标按钮，--n:0..3）与底部 52×52px 主按钮 .radial-main[aria-expanded]。',
        parameters='极坐标起始角 200°、步进 46.7°、半径 66px、纵向偏移 +20px；展开错峰 calc(var(--n)*45ms)，收起反向错峰 calc((3-var(--n))*30ms)；位移缩放 .45s var(--spring)、透明 .2s；主图标旋转 45deg（.4s）。',
        states='收起（.radial-items 带 inert 阻断 Tab 与点击）；展开（自动聚焦首项）；点击子项或 Esc 收起并归还焦点给主按钮。',
        api='aria-expanded 受控展开态，支持点击与键盘 Esc 收起。',
        behavior='利用原生 HTMLElement.inert 在收起瞬间即阻断焦点落入过渡中的子按钮；未内置点击菜单外部自动关闭。',
        migration='生产环境须补外部 pointerdown 关闭与屏幕边缘防裁切翻转；超过 5 项应换用常规下拉或命令菜单。',
        example='<div class="radial"><div class="radial-items" inert><button style="--n:0">…</button></div><button class="radial-main" aria-expanded="false">＋</button></div>',
        avoid='长文字标签菜单、多级嵌套或紧贴视口边角的无保护区域。',
        related=[],
    )

    # 8 representative original animations
    animation(
        p,
        'ink-bleed-switch',
        '墨滴开关扩散与滑块挤压',
        'toggle',
        [ink_tr, ink_js],
        effect='开启时滑块横向压扁再纵拉回弹滑向右侧，轨道墨色从左圆心呈圆形 clip-path 铺满并溅出 3 粒墨珠，滑块墨芯缩隐；关闭反向收回。',
        trigger='点击或键盘激活 .ink[role="switch"]。',
        start={'aria_checked': False, 'knob_translate_x_px': 0, 'fill_clip_path': 'circle(0 at 23px 50%)', 'core_scale': 1},
        end={'aria_checked': True, 'knob_translate_x_px': 38, 'fill_clip_path': 'circle(80px at 61px 50%)', 'core_scale': 0},
        timing={
            'duration_ms': {'knob_translate': 520, 'knob_squash': 520, 'fill_on': 640, 'fill_off': 460, 'splash': 460, 'core_show': 420, 'core_hide': 220},
            'delay_ms': {'splash_base': 40, 'splash_step': 30, 'core_show': 260, 'core_hide': 0},
            'easing': {'knob_translate': [0.3, 1.45, 0.5, 1], 'knob_squash': [0.3, 0.7, 0.4, 1], 'fill_on': [0.2, 0.75, 0.25, 1], 'fill_off': [0.5, 0, 0.3, 1], 'splash': [0.2, 0.8, 0.3, 1]},
            'spring': None,
            'repeat': False,
        },
        properties={'track_width_px': 84, 'track_height_px': 46, 'knob_size_px': 36, 'knob_travel_px': 38, 'squash_scale': [1.3, 0.84], 'squash_offset': 0.32, 'fill_max_radius_px': 80, 'splash_count': 3},
        mechanism='CSS 承担稳态位移 38px 与墨芯 scale；点击后 WAAPI 并行叠加三轨：滑块 0.32 压扁/0.68 回弹、两段式 circle() clip-path 扩散/回缩及开启态 3 粒墨珠弧线飞溅。',
        interrupt='每次切换立即 cancelMotions() 取消所有在途 WAAPI，aria-checked 同步落位无错乱。',
        accessibility='role="switch" + aria-checked；减动或暂停态跳过 WAAPI 且 CSS 时长归零。',
        performance='滑块与墨珠走合成属性，clip-path: circle() 面积仅 84×46px 且由 isolation:isolate 与 overflow:hidden 限定重绘范围。',
        use='独立设置开关、模式主开关。',
        avoid='高密度批量表格或极窄微型开关。',
    )
    animation(
        p,
        'detent-spring-dial',
        '刻度旋钮解析阻尼弹簧与吸合',
        'gesture',
        [dial_math, dial_comp, r_sp_cut, r_sp_dec, r_sp_frq, r_rb],
        effect='圆周拖动时以 0.32 柔度围绕档位微拉，超界进双曲橡皮筋；松手或键盘步进由解析阻尼弹簧归位，跨档触发数字翻动与刻度弹跳。',
        trigger='圆周指针拖动（bindDrag）或键盘方向键/PageUp/PageDown/Home/End。',
        start={'value': 4, 'turn_deg': -27, 'dragging': False},
        end={'value': '0..10 integer', 'turn_deg': '-135 + value * 27', 'dragging': False},
        timing={
            'duration_ms': {'spring_cutoff': 480, 'value_flip': 260, 'tick_pop': 300, 'knob_press': 45, 'knob_release': 130},
            'delay_ms': None,
            'easing': {'value_flip': [0.2, 0.9, 0.3, 1.2], 'tick_pop': 'ease-out', 'knob_press': [0.2, 0.8, 0.2, 1], 'knob_release': [0.2, 0.9, 0.34, 1.16]},
            'spring': {'model': 'closed-form damped harmonic oscillator', 'decay_rate': 15, 'damped_freq_rad_s': 13, 'cutoff_s': 0.48, 'velocity_clamp': 1100},
            'repeat': False,
        },
        properties={'min': 0, 'max': 10, 'sweep_deg': 135, 'step_deg': 27, 'detent_compliance': 0.32, 'rubber_band_factor': 0.35, 'rubber_band_limit_deg': 22, 'deadzone_width_ratio': 0.07, 'drag_scale': 0.96},
        mechanism='springValue 直接按真实经过秒数 t 求解析解 exp(-15t)*(d*cos(13t)+(v+15d)/13*sin(13t))，帧率无关且 0.48s 精确收敛；拖动先锁底部 90° 缺口再走 rubberBand(±135°, 22°) 与 0.32 档位柔度。',
        interrupt='再次按下立即 position.stop() 并从当前视觉角度续算偏移，不跳角；减动变更取消 WAAPI 直接定位。',
        gesture='bindDrag(horizontal:true)，触摸 7px 方向仲裁与全链路失焦/取消恢复。',
        accessibility='role="slider" 完整键盘；减动关闭 0.32 偏拉与翻转动画直接落位。',
        performance='解析公式每帧仅写自定义属性 --turn 驱动 rotate，零布局重排。',
        use='离散档位旋钮及帧率无关阻尼回弹控件。',
        avoid='无限多圈旋转编码器。',
    )
    animation(
        p,
        'hold-tremble-confirm',
        '长按蓄力填充、预警微颤与收缩对勾',
        'feedback',
        [hold_dur, hold_trm, hold_morph, hold_chk],
        effect='按住 1100ms 蓄力填满，至 55% 文字微颤预警；提前松手弹簧回退并短按提示，满时收缩为 50px 正圆反白描勾。',
        trigger='指针或键盘 Space/Enter 持续按住。',
        start={'holding': False, 'done': False, 'width_px': 168, 'fill_scale_x': 0, 'check_dashoffset': 24},
        end={'holding': False, 'done': True, 'width_px': 50, 'fill_scale_x': 1, 'check_dashoffset': 0},
        timing={
            'duration_ms': {'hold_fill': 1100, 'tremble_cycle': 110, 'width_morph': 550, 'press_scale': 250, 'check_draw': 400, 'tap_hint_threshold': 240, 'hint_visible': 1400, 'auto_reset': 1800, 'rewind_cutoff': 480},
            'delay_ms': {'tremble_ratio': 0.55, 'check_draw': 200},
            'easing': {'hold_fill': [0.45, 0, 0.6, 1], 'width_morph': [0.3, 1.45, 0.5, 1], 'check_draw': [0.16, 1, 0.3, 1]},
            'spring': {'rewind': {'decay_rate': 15, 'damped_freq_rad_s': 13, 'cutoff_s': 0.48}},
            'repeat': 'tremble infinite after 55% while holding',
        },
        properties={'button_width_idle_px': 168, 'button_width_done_px': 50, 'holding_scale': 0.965, 'tremble_x_px': 0.6, 'check_stroke_dasharray': 24},
        mechanism='蓄力用 WAAPI scale(0→1) 与延迟 55% 启动的微颤并行，1100ms 定时提交；提前松手读 getComputedStyle(fill).scale 交给 springValue 弹回 0；完成后 data-done 触发胶囊缩圆、文案 blur 淡出与对勾 dashoffset 描边。',
        interrupt='松手、pointercancel、blur、visibilitychange、keyup 均立即清定时器并从实时进度回弹；完成态阻塞重入。',
        gesture='单点按住并拦截 contextmenu 防止长按菜单打断。',
        accessibility='键盘长按等价、aria-live 播报短按提示与完成；减动下仍须按满 1100ms 维持防误触。',
        performance='蓄力阶段纯 scale/translate；完成瞬间 width 与 blur(3px) 仅作用于单按钮一次。',
        use='高危破坏性操作确认按钮。',
        avoid='常规高频提交或列表中大面积批量使用。',
    )
    animation(
        p,
        'odometer-digit-roll',
        '机械滚轮数字循环与长按加速',
        'numeric',
        [odo_roll, odo_acc, odo_js],
        effect='十位与个位按增减方向独立弹性滚动 420ms，跨 9↔0 不倒车；长按 420ms 后由 140ms 几何加速至 45ms，触边左右轻晃 300ms。',
        trigger='点击/长按加减按钮或 spinbutton 键盘步进。',
        start={'value': 8, 'leading_zero_opacity': 0.28},
        end={'value': '0..99', 'settled_wrap_zero': True},
        timing={
            'duration_ms': {'digit_roll': 420, 'boundary_nudge': 300, 'button_press': 120, 'button_release': 350},
            'delay_ms': {'hold_repeat_start': 420},
            'easing': {'digit_roll': [0.25, 1.35, 0.45, 1], 'boundary_nudge': 'ease-out', 'button_release': [0.3, 1.45, 0.5, 1]},
            'spring': None,
            'repeat': {'hold_initial_interval_ms': 140, 'hold_decay_factor': 0.86, 'hold_min_interval_ms': 45},
        },
        properties={'min': 0, 'max': 99, 'cells_per_strip': 11, 'boundary_nudge_px': 4, 'button_press_scale': 0.86},
        mechanism='每列预置 11 格（0..9,0），滚前读 DOMMatrixReadOnly(transform).m42 捕获实时 Y 像素，上升滚至索引 10 结束后静默折回 0，下降由 10 滚向目标，差值 <0.5px 直接落位。',
        interrupt='连发打断无缝续接实时 m42；松手/失焦立即清双定时器；触边清连发并重播轻晃。',
        gesture='加减按钮经 bindDrag 托管长按连发与全链路取消恢复。',
        accessibility='role="spinbutton" 完整键盘步进；减动直接切换 transform。',
        performance='纯 transform translateY/translate 合成驱动，极限 22Hz 连发仅读两列 m42。',
        use='数量、人数与小范围整数调节。',
        avoid='大数字/浮点自由录入。',
    )
    animation(
        p,
        'jelly-directional-stretch',
        '果冻方块二维橡皮筋与定向拉伸回弹',
        'gesture',
        [jel_css, jel_str, jel_rb, jel_vel, r_sp_dec],
        effect='拖动 62×62px 方块沿拖拽矢量定向拉长且垂直轴按 0.6 倍压窄，超界进入二维橡皮筋，松手携 0.35 倍速度二维阻尼弹簧弹回。',
        trigger='二维指针拖拽或键盘方向键轻推冲击。',
        start={'x_px': 0, 'y_px': 0, 'stretch': 0, 'drag_scale': 1},
        end={'x_px': 0, 'y_px': 0, 'stretch': 0, 'drag_scale': 1},
        timing={
            'duration_ms': {'spring_cutoff': 480, 'press_scale': 45, 'reduced_motion_nudge_reset': 150},
            'delay_ms': None,
            'easing': {'press_scale': [0.2, 0.8, 0.2, 1]},
            'spring': {'model': 'closed-form damped harmonic oscillator', 'decay_rate': 15, 'damped_freq_rad_s': 13, 'cutoff_s': 0.48, 'velocity_clamp': 1100},
            'repeat': False,
        },
        properties={'pad_width_px': 210, 'pad_height_px': 140, 'cube_size_px': 62, 'rubber_band_limit_px': 18, 'stretch_max': 0.18, 'stretch_divisor_px': 280, 'squash_ortho_ratio': 0.6, 'release_velocity_scale': 0.35, 'key_nudge_velocity': 300},
        mechanism='外层平移并缩放，内层以 rotate(θ) scale(1+s, 1-0.6s) rotate(-θ) 分解实现任意方向定向拉伸而不旋转方块朝向；拖动按容器缩放还原局部像素，松手以 0.35 倍速度注入二维 springValue。',
        interrupt='回弹途中再次按下立即 position.stop() 续接当前坐标；拖拽中忽略键盘 nudge；失焦自动弹回中心。',
        gesture='二维自由拖拽（bindDrag horizontal:true），自动换算容器缩放。',
        accessibility='aria-keyshortcuts 支持方向键施加 14px / 300 速度冲击；减动关闭拉伸并用 150ms 归位定时器。',
        performance='声明 will-change: transform，仅更新 transform 与 CSS 变量，零布局重排。',
        use='浮动按钮磁吸、拖拽弹性动量反馈与触觉演示。',
        avoid='承载需保持清晰齐整排版文本的卡片或表单。',
    )
    animation(
        p,
        'swipe-velocity-confirm',
        '滑动确认末端磁吸与速度阈值判定',
        'gesture',
        [swp_css, swp_mag, swp_vel, swp_pop, r_sp_dec],
        effect='向右拖拽滑块靠近最后 12px 进入平方根磁吸加速吸附；松手按位置 ≥88% 或惯性预测双规则提交并弹跳切对勾，否则携 0.4 倍速度弹回起点。',
        trigger='水平拖拽滑块或键盘聚焦激活（event.detail === 0）。',
        start={'x_px': 0, 'progress': 0, 'done': False},
        end={'x_px': 168, 'progress': 1, 'done': True},
        timing={
            'duration_ms': {'completion_bounce': 260, 'hint_wave': 1600, 'knob_press': 45, 'knob_release': 130, 'auto_reset': 1600, 'spring_cutoff': 480},
            'delay_ms': {'hint_chevron_step': 160},
            'easing': {'completion_bounce': [0.2, 0.9, 0.34, 1.16], 'hint_wave': 'ease-in-out'},
            'spring': {'model': 'closed-form damped harmonic oscillator', 'decay_rate': 15, 'damped_freq_rad_s': 13, 'cutoff_s': 0.48},
            'repeat': 'hint_wave infinite while idle',
        },
        properties={'track_width_px': 220, 'max_travel_px': 168, 'snap_zone_px': 12, 'rubber_band_limit_px': 20, 'commit_position_ratio': 0.88, 'commit_flick_min_ratio': 0.32, 'commit_flick_velocity_px_s': 450, 'commit_flick_lookahead_s': 0.12, 'cancel_velocity_scale': 0.4},
        mechanism='待机三箭头按 160ms 错峰播放 1.6s 呼吸波；过 extent-12px 映射为 snap+sqrt((x-snap)/12)*12 形成末端磁吸，外包 20px 橡皮筋；仅 pointerup(released=true) 且达位置或速度预判才提交。',
        interrupt='pointercancel/blur/visibilitychange 传 released=false 绝不误提交，平滑弹回 0；完成态阻塞重拖。',
        gesture='bindDrag(horizontal:true)，触摸 7px 横纵仲裁与 100ms 速度窗口。',
        accessibility='原生 <button> 滑块支持键盘 Space/Enter 直接确认，aria-live 播报 Confirmed，减动停掉箭头波浪。',
        performance='填充层 scaleX 与滑块 translateX/scale 全属合成属性，零重排。',
        use='支付确认、解锁、单手防误触提交条。',
        avoid='高频普通点击操作或宽度不足 180px 的极窄容器。',
    )
    animation(
        p,
        'like-burst-feedback',
        '点赞爆发四轨联动与无重叠滚数',
        'feedback',
        [lik_css, lik_js, lik_roll, lik_spk],
        effect='点赞同步触发 520ms 心形 5 段弹跳、520ms 冲击波环、延迟 60ms 的 8 粒奇偶半径火花与 380ms 新旧计数同速无重叠滚动；取消仅克制 240ms 轻缩不放礼花。',
        trigger='点击或键盘激活 .like[aria-pressed]。',
        start={'aria_pressed': False, 'count': 128, 'heart_scale': 1, 'ring_opacity': 0},
        end={'aria_pressed': True, 'count': 129, 'heart_scale': 1, 'ring_opacity': 0},
        timing={
            'duration_ms': {'heart_like': 520, 'heart_unlike': 240, 'ring': 520, 'sparks': 560, 'count_roll': 380, 'fill_color': 250},
            'delay_ms': {'sparks': 60},
            'easing': {'heart': 'ease-out', 'ring': [0.2, 0.7, 0.3, 1], 'sparks': [0.15, 0.75, 0.3, 1], 'count_roll': [0.2, 0.9, 0.3, 1.12]},
            'spring': None,
            'repeat': False,
        },
        properties={'button_size_px': 54, 'spark_count': 8, 'spark_radius_odd_px': 34, 'spark_radius_even_px': 42, 'count_roll_translate_y_pct': 100},
        mechanism='状态与数字先同步提交；新旧数字叠在同一 grid-area:1/1，以相同 380ms 时长与微过冲曲线分别 ±100%→0 与 0→∓100%，恒隔一整行高永不重叠；8 粒火花按奇偶半径 34/42px 与粒径 6/4px 错落放射。',
        interrupt='快速连点立即 replaceChildren 更新数字槽，确保读数与真实计数一致，静态火花节点复播不泄漏 DOM。',
        accessibility='aria-pressed + 计数 aria-live="polite"；减动直接切换实心与数字。',
        performance='四条 WAAPI 全作用于 scale/transform/opacity，8 个火花节点静态复用，零布局重排。',
        use='点赞、收藏、投票加一等正向情绪反馈。',
        avoid='严肃金融确认或无正向情绪意义的普通开关。',
    )
    animation(
        p,
        'paper-fold-loader',
        '纸张折叠 3D 透视折页加载器',
        'loading',
        [pfd_def, pfd_dfl, pfd_ani, pfd_prv, pfd_edt, r_site_load],
        effect='三张由 color-mix 区分浓淡的纸页在 3D 透视内以负相位延迟依次沿左下折痕掀起、微幅回摆后归位，2.4s 无限循环。',
        trigger='挂载自动循环，支持 Shadow DOM 精准暂停/续播与参数调节。',
        start={'keyframe_pct': '0%,15%,90%,100%', 'rotate_z_deg': -38, 'rotate_y_deg': 0},
        end={'peak_pct': 49, 'rotate_z_deg': -52, 'rotate_y_deg': -68, 'settle_rotate_y_deg': 8},
        timing={
            'duration_ms': 2400,
            'delay_ms': {'leaf_back_ms': -30, 'leaf_middle_period_ratio': -0.065, 'leaf_front_period_ratio': -0.13},
            'easing': {'fold': [0.58, 0.03, 0.24, 0.99]},
            'spring': None,
            'repeat': 'infinite',
        },
        properties={'default_size_px': 86, 'editor_size_range_px': [16, 160], 'perspective_size_ratio': 1.7, 'leaf_ink_pct': [20, 37, 67], 'peak_rotate_y_deg': -68, 'front_delay_ratio': -0.13},
        mechanism='通过 --size/--color/--period 契约与 3 枚 .leaf 在 preserve-3d 空间内用负延迟保持首帧即动态；预览经 Shadow DOM 挂载，由 shadowRoot.getAnimations() 精确 pause()/play() 实现离屏与滚动冻结不重置。',
        interrupt='离屏卸载节点，暂停或快速滚动时冻结在当前帧，恢复无缝续播。',
        accessibility='外层 role="status" aria-label="Loading"，内部图形 aria-hidden="true"，内置 prefers-reduced-motion 暂停动画。',
        performance='纯 CSS 3D transform 关键帧无 JS 每帧负担，尺寸紧凑且画廊自动节流离屏实例。',
        use='不确定时长等待占位与轻量详情打开加载指示（站内复用为 18px/1.45s 徽标）。',
        avoid='需精确百分比的确定进度或低端环境大面积平铺。',
    )
    return p
