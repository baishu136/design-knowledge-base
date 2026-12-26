"""Pinned-source research data for Uiverse Galaxy (uiverse-io/galaxy). Read-only analysis."""
from build import project, doc, token, source, dump, component, animation

PID = 'uiverse-galaxy'
SHA = 'adbd2adde0a299a3956ea288fb444ec01891ca41'
REPO = 'https://github.com/uiverse-io/galaxy'
BASE = 'projects/uiverse-galaxy/'
SCAN_DATE = '2026-12-26'


def build_project():
    p = project(
        PID,
        'source-repositories/uiverse-galaxy-' + SHA[:12],
        REPO,
        SHA,
        'archive-adbd2adde0a2',
        ['Web'],
        ['HTML', 'CSS', 'Tailwind CSS (subset)', 'Inline SVG'],
        '社区开源纯声明式 UI 片段归档库：涵盖 11 类共 3,802 份无 JS 单文件 HTML/CSS/Tailwind 控件与加载器。无全局统一 Token 或主题框架，核心价值在于纯 CSS 状态机、局部自定义属性封装与高频视觉材质/微交互惯用法。',
        dict(
            buttons=['Buttons'],
            cards=['Cards'],
            switches=['Toggle-switches'],
            inputs=['Inputs', 'Forms'],
            selection=['Checkboxes', 'Radio-buttons'],
            overlays=['Tooltips', 'Notifications'],
            loaders=['loaders'],
            patterns=['Patterns'],
        ),
    )
    p.update(
        license='MIT',
        analysis_date=SCAN_DATE,
        legal=(
            '上游 LICENSE 为 MIT License（Copyright (c) 2023 Uiverse.io）。分发、修改或摘录需保留版权与许可全文。'
            '上游 README 另强调：复用具体社区作品时建议同时署名原社区作者（文件名前缀 <author>）与 Uiverse.io。'
            '本轮精选的 6 个代表性控件与 7 组纯 CSS 动效均已核查零外部 URL、零第三方品牌商标；'
            '原仓中含外部链接（161 份）或含第三方商标图标的社区投稿不在本库复用范围内。'
            '本轮引用的主要社区作者包括 cssbuttons-io、Galahhad、AbanoubMagdy1、joe-watson-sbf、Shoh2008、'
            'elijahgummer、satyamchaudharydev，以及设计语言对比引用的 Allyhere、adamgiebl、mayurd8862、'
            'SteveBloX、Clenio21、njesenberger、csemszepp、alexruix、JulanDeAlb、Yaya12085 等。'
        ),
        scan_extensions=['.html', '.md'],
        extra_patterns={
            'css-state-machine': r':checked|:focus-visible|:has\(|peer-checked:|cubic-bezier|preserve-3d|backface-visibility|stroke-dashoffset|backdrop-filter|mask-composite|prefers-reduced-motion'
        },
        omit_source_text=True,
        initial_review=dict(
            branch='main',
            commit=SHA,
            commit_date='2024-09-02T14:32:05Z',
            verified_blobs=3804,
            archive_sha256='4fad5b896f0b03f59c54667b3b6cec2ee8a7481e4e4e0350c9674f41ab87a321',
            notes='首次建档即以固定提交按 Git 树校验全部 3,804 个文件，精选 7 组无外链纯 CSS 动效。',
        ),
        metadata=dict(
            name='Uiverse Galaxy',
            version_source='commit-snapshot (repository has no package.json or release tag)',
            priority_modules=[
                'Buttons/cssbuttons-io_evil-monkey-41.html',
                'Toggle-switches/Galahhad_modern-quail-75.html',
                'Inputs/AbanoubMagdy1_afraid-yak-99.html',
                'Cards/joe-watson-sbf_little-goat-24.html',
                'Checkboxes/Shoh2008_perfect-mouse-3.html',
                'Tooltips/elijahgummer_slimy-bobcat-84.html',
                'loaders/satyamchaudharydev_afraid-horse-51.html',
            ],
            not_portable=[
                '511 份片段含顶层裸标签选择器（button/input/body）及 3 份全局 * 重置，不可直接并入宿主全局样式表',
                '311+ 份用 display:none/hidden 隐藏原生表单控件、528 份设 outline:none 且仅 39 份有 :focus-visible，直接粘贴会破坏键盘与读屏无障碍',
                '全仓仅 7 份出现 prefers-reduced-motion（含 1 份空规则），无限循环与 3D 翻转迁移时必须补减动降级',
                '单个作品局部 --* 变量与色值不构成全库统一设计 Token，且 161 份含外部 URL 片段不纳入本库可移植范围',
            ],
        ),
        boundary=(
            '全仓共 3,804 文件（3,802 份 .html 片段分布于 11 个目录，3,369 份纯 CSS、433 份 Tailwind CSS，零 <script>）。'
            '本轮完成全仓定量特征与无障碍审计，并精选 6 个代表性控件范式与 7 组纯 CSS 动效机制建档。'
            '原仓库未构建运行，全部条目为 source-verified 静态源码分析；浏览器交互演示均为独立隔离重写版，已修补原片段的全局样式污染与键盘无障碍缺陷，具体差异见各 example.json。'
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
            commit_date='2024-09-02T14:32:05Z',
            tree='197355bfd19bbddc231840f9d8e64e8ddb0ffa2e',
            tree_truncated=False,
            archive=f'https://codeload.github.com/uiverse-io/galaxy/zip/{SHA}',
            bytes=4458371,
            sha256='4fad5b896f0b03f59c54667b3b6cec2ee8a7481e4e4e0350c9674f41ab87a321',
            verified_blobs=3804,
            verification='Matched all 3,804 extracted archive files to Git blob SHA-1 in the recursive GitHub tree. No upstream scripts run.',
        ),
    )

    ref = lambda path, symbol, needle=None: source(p, path, symbol, needle)

    # Core repo docs & representative cross-category references
    r_readme = ref('README.md', 'Galaxy overview', 'a collection of over 3000 unique UI elements')
    r_attr = ref('README.md', 'Licensing and Attribution', '## Licensing and Attribution')
    r_lic = ref('LICENSE', 'MIT License', 'Copyright (c) 2023 Uiverse.io')

    # Featured 7 clean no-external-URL works
    F_BTN = 'Buttons/cssbuttons-io_evil-monkey-41.html'
    F_TOG = 'Toggle-switches/Galahhad_modern-quail-75.html'
    F_INP = 'Inputs/AbanoubMagdy1_afraid-yak-99.html'
    F_CRD = 'Cards/joe-watson-sbf_little-goat-24.html'
    F_CHK = 'Checkboxes/Shoh2008_perfect-mouse-3.html'
    F_TIP = 'Tooltips/elijahgummer_slimy-bobcat-84.html'
    F_LDR = 'loaders/satyamchaudharydev_afraid-horse-51.html'

    # Supplemental design-language comparison works
    S_DONATE = 'Buttons/Allyhere_strong-pug-22.html'
    S_NEU = 'Buttons/adamgiebl_lucky-donkey-6.html'
    S_NEON = 'Buttons/mayurd8862_bad-newt-60.html'
    S_SWEEP = 'Buttons/adamgiebl_pink-chicken-70.html'
    S_TWBTN = 'Buttons/adamgiebl_purple-wasp-14.html'
    S_GLASS = 'Cards/SteveBloX_dangerous-warthog-85.html'
    S_CONIC = 'Cards/Clenio21_stale-sloth-57.html'
    S_LEVER = 'Toggle-switches/njesenberger_brave-firefox-90.html'
    S_POLLUTE = 'Toggle-switches/Nawsome_green-turkey-32.html'
    S_MATINP = 'Inputs/alexruix_slippery-snail-18.html'
    S_HAMB = 'Checkboxes/JulanDeAlb_tall-swan-6.html'
    S_TWCHK = 'Checkboxes/gamerlord295_shaggy-mule-36.html'
    S_HASRAD = 'Radio-buttons/Yaya12085_orange-eagle-19.html'
    S_RST = 'Radio-buttons/coding-masala_polite-monkey-88.html'
    S_TIPZ = 'Tooltips/Siyu1017_giant-catfish-51.html'
    S_PAT = 'Patterns/csemszepp_nasty-snake-68.html'
    S_NOTIF = 'Notifications/alexruix_gentle-octopus-87.html'
    S_FORM = 'Forms/alexruix_fat-cobra-72.html'
    S_EMPTYRM = 'loaders/VashonG_spicy-crab-68.html'

    # Source refs for featured components & animations
    b_root = ref(F_BTN, 'button (3D pushable root)', 'touch-action: manipulation;')
    b_shadow = ref(F_BTN, '.shadow', 'background: hsl(0deg 0% 0% / 0.25);')
    b_edge = ref(F_BTN, '.edge', 'hsl(340deg 100% 16%) 0%,')
    b_front = ref(F_BTN, '.front', 'background: hsl(345deg 100% 47%);')
    b_pad = ref(F_BTN, '.front padding', 'padding: 12px 27px;')
    b_rest = ref(F_BTN, '.front rest transform', 'transform: translateY(-4px);')
    b_hover = ref(F_BTN, 'button:hover .front', 'transform: translateY(-6px);')
    b_active = ref(F_BTN, 'button:active .front', 'transform: translateY(-2px);')
    b_sh_hov = ref(F_BTN, 'button:hover .shadow', 'transform: translateY(4px);')
    b_sh_act = ref(F_BTN, 'button:active .shadow', 'transform: translateY(1px);')
    b_focus = ref(F_BTN, 'button:focus:not(:focus-visible)', 'button:focus:not(:focus-visible)')

    t_w = ref(F_TOG, '.switch custom properties', '--switch-width: 46px;')
    t_h = ref(F_TOG, '--switch-height', '--switch-height: 24px;')
    t_bg = ref(F_TOG, '--switch-checked-bg', '--switch-checked-bg: rgb(0, 218, 80);')
    t_tr = ref(F_TOG, '--switch-transition', '--switch-transition: all .2s cubic-bezier(0.27, 0.2, 0.25, 1.51);')
    t_dia = ref(F_TOG, '--circle-diameter', '--circle-diameter: 18px;')
    t_inp = ref(F_TOG, '.switch input hidden', '.switch input {')
    t_eff = ref(F_TOG, '.slider::before', 'height: var(--effect-height);')
    t_chk = ref(F_TOG, '.switch input:checked+.slider .checkmark', '.switch input:checked+.slider .checkmark {')
    t_cir = ref(F_TOG, '.switch input:checked+.slider .circle', '.switch input:checked+.slider .circle {')

    i_idx = ref(F_INP, '.wave-group HTML --index', 'style="--index: 0"')
    i_base = ref(F_INP, '.wave-group .input', 'border-bottom: 1px solid #515151;')
    i_delay = ref(F_INP, '.wave-group .label-char', 'transition-delay: calc(var(--index) * .05s);')
    i_act = ref(F_INP, '.wave-group floating label active', 'transform: translateY(-20px);')
    i_bar = ref(F_INP, '.wave-group .bar:before/.bar:after', 'background: #5264AE;')
    i_exp = ref(F_INP, '.wave-group underline focus expand', '.wave-group .input:focus ~ .bar:before,')

    c_persp = ref(F_CRD, '.flip-card', 'perspective: 1000px;')
    c_dur = ref(F_CRD, '.flip-card-inner transition', 'transition: transform 0.8s;')
    c_3d = ref(F_CRD, '.flip-card-inner', 'transform-style: preserve-3d;')
    c_hov = ref(F_CRD, '.flip-card:hover .flip-card-inner', '.flip-card:hover .flip-card-inner {')
    c_bf = ref(F_CRD, '.flip-card-front/.flip-card-back', '-webkit-backface-visibility: hidden;')
    c_back = ref(F_CRD, '.flip-card-back', 'background: linear-gradient(120deg, rgb(255, 174, 145) 30%, coral 88%,')

    k_pri = ref(F_CHK, '.checkbox-wrapper-33 tokens', '--c-primary: #5F11E8;')
    k_tb = ref(F_CHK, '--t-base', '--t-base: 0.4s;')
    k_tf = ref(F_CHK, '--t-fast', '--t-fast: 0.2s;')
    k_eo = ref(F_CHK, '--e-out', '--e-out: cubic-bezier(.11,.29,.18,.98);')
    k_vh = ref(F_CHK, '.visuallyhidden', 'clip: rect(0 0 0 0);')
    k_dash = ref(F_CHK, '.icon-checkbox path', 'stroke-dasharray: 30px, 31px;')
    k_rip = ref(F_CHK, 'checked ripple trigger', '.checkbox-wrapper-33 .checkbox__trigger:checked + .checkbox__symbol:after {')
    k_draw = ref(F_CHK, 'checked stroke draw', 'stroke-dashoffset: 0px;')
    k_foc = ref(F_CHK, ':focus ring', 'box-shadow: 0 0 0 0.25em var(--c-primary-20-percent-opacity);')
    k_kf = ref(F_CHK, '@keyframes ripple-33', '@keyframes ripple-33 {')

    p_bg = ref(F_TIP, '.tooltip-container', '--background: #22d3ee;')
    p_init = ref(F_TIP, '.tooltip initial transform', 'transform: translateX(-50%) translateY(-10%);')
    p_tr = ref(F_TIP, '.tooltip transition', 'transition: all 0.3s cubic-bezier(0.68, -0.55, 0.27, 1.55);')
    p_hov = ref(F_TIP, '.tooltip-container:hover .tooltip', '.tooltip-container:hover .tooltip {')

    l_sz = ref(F_LDR, '.spinner --size', '--size: 30px;')
    l_clr = ref(F_LDR, '.spinner custom properties', '--first-block-clr: #005bba;')
    l_up = ref(F_LDR, '.spinner::before up animation', 'animation: up 2.4s cubic-bezier(0, 0, 0.24, 1.21) infinite;')
    l_dn = ref(F_LDR, '.spinner::after down animation', 'animation: down 2.4s cubic-bezier(0, 0, 0.24, 1.21) infinite;')
    l_kfd = ref(F_LDR, '@keyframes down', '@keyframes down {')
    l_kfu = ref(F_LDR, '@keyframes up', '@keyframes up {')

    # Supplemental refs for design-language docs
    s_donate_h = ref(S_DONATE, '.btn-donate min-height', 'min-height: 44px;')
    s_donate_r = ref(S_DONATE, '.btn-donate --radii', '--radii: 0.5em;')
    s_donate_rm = ref(S_DONATE, '.btn-donate reduced motion', '@media (prefers-reduced-motion: reduce)')
    s_donate_fc = ref(S_DONATE, '.btn-donate focus ring', '.btn-donate:is(:focus, :focus-visible, :active)')
    s_neu = ref(S_NEU, 'neumorphism dual shadow', 'box-shadow: 6px 6px 12px #c5c5c5,')
    s_neon = ref(S_NEON, 'neon multi-layer glow', 'box-shadow: 0 0 25px rgb(232, 97, 124),')
    s_sweep_ls = ref(S_SWEEP, '.cssbuttons-io letter-spacing', 'letter-spacing: 0.05em;')
    s_sweep_tr = ref(S_SWEEP, '.cssbuttons-io skew sweep', 'transition: transform 0.4s cubic-bezier(0.3, 1, 0.8, 1);')
    s_twbtn = ref(S_TWBTN, 'Tailwind gradient border button', 'p-[2px] bg-black rounded-[16px]')
    s_glass = ref(S_GLASS, 'glassmorphism card', 'backdrop-filter: blur(6px);')
    s_conic_m = ref(S_CONIC, 'conic-gradient mask-composite border', 'mask-composite: exclude;')
    s_conic_w = ref(S_CONIC, 'hue card --border-width', '--border-width: 4px;')
    s_lever_k = ref(S_LEVER, 'skeuomorphic lever knob', '--knob-size: 1.75em;')
    s_lever_m = ref(S_LEVER, 'mask-image clipping', '-webkit-mask-image: linear-gradient(to bottom, #000 62.125%, transparent 50%);')
    s_lever_h = ref(S_LEVER, '@media (hover: hover) + focus-visible', '@media (hover: hover)')
    s_pollute_g = ref(S_POLLUTE, 'global *, html, body pollution', '*,')
    s_pollute_v = ref(S_POLLUTE, 'undefined --duration variable', 'transition: background-color var(--duration) ease, transform calc(var(--duration) * 1.5) ease;')
    s_matinp = ref(S_MATINP, 'Material floating label', 'transition: border 150ms cubic-bezier(0.4,0,0.2,1);')
    s_hamb = ref(S_HAMB, 'SVG hamburger morph', 'stroke-dashoffset: -32.42;')
    s_twchk = ref(S_TWCHK, 'Tailwind peer-checked checkbox', 'peer-checked:bg-[#7152f3]')
    s_hasrad = ref(S_HASRAD, ':has(input:checked) slider', '.radio-input label:nth-child(2):has(input:checked) ~ .selection')
    s_rst = ref(S_RST, 'global * and body reset', 'background-color: #f1f1f1;')
    s_tipz = ref(S_TIPZ, 'pure transform tooltip + z-index 99999', 'z-index: 99999;')
    s_pat_s = ref(S_PAT, 'pattern tile unit', '--s: 75px;')
    s_pat_g = ref(S_PAT, 'repeating-conic-gradient pattern', 'repeating-conic-gradient(from 45deg, #a31e39 0 25%, #31570e 0 50%);')
    s_notif = ref(S_NOTIF, 'multi-stage notification keyframes', 'animation: slideIn 1s ease-in-out 1.25s forwards;')
    s_form = ref(S_FORM, 'dark login form card', 'text-transform: uppercase;')
    s_emptyrm = ref(S_EMPTYRM, 'empty reduced-motion media block', '@media (prefers-reduced-motion) {')

    # Design language docs
    doc(
        p,
        'design-language/overview.md',
        '''Uiverse Galaxy 是社区开源的纯声明式 UI 片段归档库，全仓共 3,804 个文件（3,802 份 `.html` 片段分布在 11 个目录 + `README.md` 与 `LICENSE`），覆盖 927 位社区作者，零 `<script>`。按形态分为纯 HTML+`<style>`（3,369 份，88.6%）与 Tailwind CSS（433 份，11.4%）。

| 目录 | 文件数 | 纯 CSS | Tailwind | 含 `@keyframes` |
|---|---:|---:|---:|---:|
| `Buttons` | 1,231 | 1,082 | 149 | 284 |
| `Cards` | 726 | 602 | 124 | 184 |
| `loaders` | 718 | 697 | 21 | 694 |
| `Toggle-switches` | 260 | 241 | 19 | 37 |
| `Inputs` | 226 | 190 | 36 | 27 |
| `Forms` | 180 | 129 | 51 | 16 |
| `Checkboxes` | 171 | 157 | 14 | 46 |
| `Patterns` | 103 | 103 | 0 | 3 |
| `Radio-buttons` | 102 | 96 | 6 | 27 |
| `Tooltips` | 62 | 49 | 13 | 15 |
| `Notifications` | 23 | 23 | 0 | 23 |

**分析**：Galaxy 不是单一应用的设计系统，也不存在全库统一 Token 或主题架构。正确用法是将其作为“纯 CSS 状态机、材质与微交互模式词典”，抽取交互机制与缓动结构，隔离样式命名空间并接入宿主色彩与无障碍规范，绝不将单个社区作品的色值或尺寸冒充全库规范。''',
        [r_readme, r_attr, r_lic, s_twbtn, s_pat_g, s_notif],
    )
    doc(
        p,
        'design-language/colors.md',
        '''Galaxy 不存在全局色彩 Token 系统。成熟社区作品（全仓 566 份）在根类上声明局部 `--*` 自定义属性实现自给自足换肤，例如 `Galahhad_modern-quail-75.html` 的 `--switch-bg` / `--switch-checked-bg`，以及 `Shoh2008_perfect-mouse-3.html` 的 `--c-primary` 与 10%/20% 透明派生色。

高频色彩策略有三类：
1. **同色相 HSL 明度阶梯**：如 `cssbuttons-io_evil-monkey-41.html` 用 `340deg–345deg` 不同亮度（47% 顶面、32%/16% 侧壁）与半透明黑影营造真实立体键帽。
2. **暗色舞台高饱和发光与渐变**：大量片段假设 `#212121` 深色舞台，使用霓虹单色多层投影（`mayurd8862_bad-newt-60.html`）或深灰表单表面（`alexruix_fat-cobra-72.html`）。
3. **中性浅灰新拟态**：同底色表面配暗/亮双反向外阴影（`adamgiebl_lucky-donkey-6.html`）。

**分析**：浅色宿主直接嵌入假设深色舞台的片段会导致白字失明，迁移时必须把硬编码色值重映射到宿主语义色并复测对比度。''',
        [k_pri, b_front, b_edge, t_bg, s_neon, s_neu, s_form],
    )
    doc(
        p,
        'design-language/typography.md',
        '''全仓仅 641 份（16.9%）声明了 `font-family`，其余依赖宿主字体继承或 `font-family: inherit`。按钮与展示卡片偏爱 `16px–18px`（`1rem`–`1.1rem`）、中粗到超粗字重（`500`–`900`），高频结合 `letter-spacing`（455 份，如 `0.05em`）与 `text-transform: uppercase`（380 份）。

浮动标签输入框存在两种缩放路径：`AbanoubMagdy1_afraid-yak-99.html` 直接插值 `font-size: 18px -> 14px`，而 `alexruix_slippery-snail-18.html` 使用 `transform: translateY(-50%) scale(0.8)` 避免字号重排。

**分析**：Tooltip 等提示高频使用 `white-space: nowrap`，在中英文长文案与固定宽度结合时容易截断，迁移时须解除硬编码宽度并尽量用 `scale()` 替代 `font-size` 过渡。''',
        [s_sweep_ls, s_form, s_neon, i_act, s_matinp],
    )
    doc(
        p,
        'design-language/spacing.md',
        '''全仓 **61.4%（2,333 份）** 声明了固定 `px` 宽高，带有明显的 Uiverse 编辑器模板痕迹（例如大量卡片为 `190px × 254px`，输入框常见 `200px`，开关常见 `46px × 24px`）。

另一派（1,070 份）用 `em` 或局部 `calc()` 保持等比缩放，如 `Galahhad_modern-quail-75.html` 用 `--switch-offset: calc((var(--switch-height) - var(--circle-diameter)) / 2)` 居中滑块，`njesenberger_brave-firefox-90.html` 以 `--knob-size: 1.75em` 全量缩放，`Allyhere_strong-pug-22.html` 显式设 `min-height: 44px` 保障触控热区。`Patterns/` 全部使用 `100%` 填充加瓦片单元 `--s`（如 `75px`）。

**分析**：迁移到业务系统前应将固定宽高改写为 `min-width`/`min-height`/`aspect-ratio`，避免文案折行溢框。''',
        [t_w, s_lever_k, s_donate_h, b_pad, c_persp, s_pat_s],
    )
    doc(
        p,
        'design-language/materials.md',
        '''零图片、纯 CSS 材质是 Galaxy 最突出的工程资料价值，高频分为六类：
1. **三层立体键帽（3D Pushable）**：独立 `.shadow` + `.edge` + `.front`（`cssbuttons-io_evil-monkey-41.html`）。
2. **新拟态双外阴影（Neumorphism）**：`6px 6px 12px #c5c5c5, -6px -6px 12px #ffffff`（`adamgiebl_lucky-donkey-6.html`）。
3. **霓虹辉光（Neon Glow）**：多层同色内外 `box-shadow` 叠加（`mayurd8862_bad-newt-60.html`）。
4. **玻璃态（Glassmorphism）**：半透明表面 + `1px` 描边 + `backdrop-filter: blur(6px)`（全仓 117 份，代表 `SteveBloX_dangerous-warthog-85.html`）。
5. **镂空旋转渐变边框**：`conic-gradient` + `mask-composite: exclude` + `hue-rotate`（`Clenio21_stale-sloth-57.html`）。
6. **拟物渐变裁切与平铺图案**：`mask-image` 裁切金属拨杆（`njesenberger_brave-firefox-90.html`），以及 `Patterns/` 的 103 份零图片 `repeating-conic-gradient` 无缝纹理（`csemszepp_nasty-snake-68.html`）。

**分析**：高模糊半径 `backdrop-filter`、大面积 `mask-composite` 与持续 `hue-rotate` 在低端设备或多卡同屏时具有静态渲染成本风险，迁移前须限制实例数并测帧耗时。''',
        [b_shadow, s_neu, s_neon, s_glass, s_conic_m, s_lever_m, s_pat_g],
    )
    doc(
        p,
        'design-language/icons.md',
        '''Galaxy 不依赖外部图标字体，图标分为三类：
1. **内联 `<svg>`（1,228 份，32.3%）**：通过 `currentColor` 随状态变色，常见于开关双态图标缩放互换（`Galahhad_modern-quail-75.html` 的 `.cross` / `.checkmark`）。
2. **SVG 路径描边变形（102 份）**：用 `stroke-dasharray` + `stroke-dashoffset` 逐笔绘出对勾（`Shoh2008_perfect-mouse-3.html`），或用单条连续曲线 600ms 变形汉堡与叉号（`JulanDeAlb_tall-swan-6.html`）。
3. **纯 CSS 伪元素几何（1,499 份含 `::before`/`::after`）**：旋转三角箭头、斜切滑扫遮罩（`adamgiebl_pink-chicken-70.html`）与双块加载器。

**分析**：装饰性内联 SVG 迁移时须补 `aria-hidden="true"`，由外层按钮或 `<label>` 承担语义名称。''',
        [t_chk, k_dash, s_hamb, s_tipz, s_sweep_tr],
    )
    doc(
        p,
        'design-language/layout.md',
        '''Galaxy 不包含页面级布局、导航或响应式断点，所有片段均默认居中渲染于四周留白充裕的单元素预览舞台。

集成进真实界面需警惕三大布局边界：
1. **溢出裁切**：Tooltip（`top: -100%`）、Checkbox 涟漪（`scale(20)` 约 5em 直径）与 3D 翻转卡片（`rotateY(180deg)` 在透视下探出盒边）在 `overflow: hidden` 滚动容器内会被截断。
2. **堆叠上下文失控**：67 份片段硬编码 `z-index: 999` 至 `99999`（如 `Siyu1017_giant-catfish-51.html`），另有负 `z-index` 依赖宿主建立 `isolation: isolate`。
3. **相对视口单位**：部分加载器依赖 `vmin`，嵌入窄卡或按钮内易比例失调。''',
        [p_hov, s_tipz, c_persp, k_kf, s_pat_s],
    )
    doc(
        p,
        'architecture/overview.md',
        '''全部 3,802 份片段严格采用 `<author>_<slug>.html` 命名并在头部注释写明 `From Uiverse.io by <author> - Tags: ...`。纯 CSS 片段由一段 HTML 紧接 `<style>` 构成；Tailwind 片段（433 份）不含 `<style>`，依赖宿主 Tailwind 构建与 JIT 任意值支持。

**四大样式污染实证（不可直接粘贴到全局样式表）**：
- 高频通用类名（`.card`/`.button`/`.switch`/`.slider`/`.tooltip`/`.loader`）跨作品必然碰撞；
- **511 份**含顶层裸标签规则（如 `cssbuttons-io_evil-monkey-41.html` 的顶层 `button {`）；
- **3 份**含全局 `*` 与 `body` 重置（如 `coding-masala_polite-monkey-88.html`、`Nawsome_green-turkey-32.html`，后者还引用了未定义的孤儿变量 `var(--duration)`）；
- 含硬编码 `id` 的单选/复选片段多实例复用时会发生 `<label for>` 指向冲突。

**分析（推荐隔离方案）**：生产落地优先使用 Web Component + Shadow DOM、CSS Modules、Vue Scoped 或 CSS `@scope`，同时清理 `body`/`*`/裸标签规则，并以唯一 ID 生成器替代硬编码 `id`。''',
        [b_root, s_rst, s_pollute_g, s_pollute_v, s_twchk, s_hasrad],
    )
    doc(
        p,
        'interactions/overview.md',
        '''Galaxy 零 JS 运行时，沉淀了四类纯 CSS 状态机：
1. **指针/焦点伪类机**：`:hover`（1,829）、`:active`（597）、`:focus`（460）、`:focus-visible`（39）。
2. **Checkbox/Radio 兄弟组合器（`:checked +` / `~`）**：539 份作品以原生表单元素保存布尔/枚举状态，Tailwind 对应 `peer-checked:`（152 份）。
3. **现代父选择 `:has(input:checked)`**：40 份作品（如 `Yaya12085_orange-eagle-19.html`）免除了 input 必须外置的 DOM 限制。
4. **表单校验伪类 `:focus` + `:valid`**：驱动浮动标签常驻顶部，但强绑定 `required`。

**无障碍审计实证（迁移必补项）**：
- ≥311 份用 `display: none` / `hidden` 隐藏原生 `<input>` 导致键盘不可达，仅 34 份（0.89%）正确采用 `.visuallyhidden`（如 `Shoh2008_perfect-mouse-3.html`）；
- 528 份清空 `outline: none`，仅 39 份（1.03%）提供 `:focus-visible`（典范：`cssbuttons-io_evil-monkey-41.html`、`Allyhere_strong-pug-22.html`、`njesenberger_brave-firefox-90.html`）；
- 全仓仅 7 份（0.18%）含 `prefers-reduced-motion`（正面典范 `Allyhere_strong-pug-22.html`，反面空壳 `VashonG_spicy-crab-68.html`），仅 2 份含 `@media (hover: hover)`；纯 `:hover` 的翻转卡与 Tooltip 在键盘与触屏下不可达，生产须补 `:focus-within` / 按钮切换与 `aria-describedby`。''',
        [s_lever_h, k_vh, k_foc, b_focus, s_donate_rm, s_donate_fc, s_emptyrm, s_hasrad],
    )

    # Local representative tokens (explicitly scoped per work, never claimed as global library tokens)
    tok_rows = [
        ('pushable.front.bg', 'hsl(345deg 100% 47%)', 'color', '3D 按压按钮顶面亮红色（cssbuttons-io 局部参数）', b_front, 'all'),
        ('pushable.radius', 12, 'px', '3D 按压按钮三层统一圆角（cssbuttons-io 局部参数）', b_pad, 'all'),
        ('pushable.release.duration', 600, 'ms', '3D 按钮松开回弹过渡时长（cssbuttons-io 局部参数）', b_rest, 'all'),
        ('pushable.hover.easing', [0.3, 0.7, 0.4, 1.5], 'cubic-bezier', '3D 按钮悬停预抬升过冲缓动（cssbuttons-io 局部参数）', b_hover, 'all'),
        ('pushable.press.duration', 34, 'ms', '3D 按钮按压瞬时下陷时长（cssbuttons-io 局部参数）', b_active, 'all'),
        ('donate.min-height', 44, 'px', '触控友好按钮最小高度（Allyhere 局部参数）', s_donate_h, 'all'),
        ('donate.radii', 0.5, 'em', '按钮局部圆角变量 --radii（Allyhere）', s_donate_r, 'all'),
        ('bubble-toggle.switch-width', 46, 'px', '胶囊图标开关局部 --switch-width（Galahhad）', t_w, 'all'),
        ('bubble-toggle.switch-height', 24, 'px', '胶囊图标开关局部 --switch-height（Galahhad）', t_h, 'all'),
        ('bubble-toggle.circle-diameter', 18, 'px', '胶囊开关圆形滑块局部 --circle-diameter（Galahhad）', t_dia, 'all'),
        ('bubble-toggle.switch-checked-bg', 'rgb(0, 218, 80)', 'color', '胶囊开关开启态绿色 --switch-checked-bg（Galahhad）', t_bg, 'all'),
        ('bubble-toggle.switch-transition', 'all .2s cubic-bezier(0.27, 0.2, 0.25, 1.51)', 'transition', '胶囊开关弹性过冲过渡变量（Galahhad）', t_tr, 'all'),
        ('lever-toggle.knob-size', 1.75, 'em', '拟物拨杆开关球头局部 --knob-size（njesenberger）', s_lever_k, 'all'),
        ('wave-input.underline-color', '#5264AE', 'color', '波浪标签输入框聚焦下划线高亮色（AbanoubMagdy1）', i_bar, 'all'),
        ('wave-input.char-stagger', 0.05, 's', '波浪浮动标签单字符级联延迟步长（AbanoubMagdy1）', i_delay, 'all'),
        ('material-input.easing', [0.4, 0, 0.2, 1], 'cubic-bezier', 'Material 单节点浮动标签标准缓动（alexruix）', s_matinp, 'dark'),
        ('flip-card.perspective', 1000, 'px', '3D 翻转卡片透视视距（joe-watson-sbf）', c_persp, 'all'),
        ('flip-card.duration', 0.8, 's', '3D 翻转卡片 Y 轴 180° 过渡时长（joe-watson-sbf）', c_dur, 'all'),
        ('glass-card.backdrop-blur', 6, 'px', '玻璃态卡片背景模糊半径（SteveBloX）', s_glass, 'light'),
        ('hue-card.border-width', 4, 'px', '镂空流光边框卡片局部 --border-width（Clenio21）', s_conic_w, 'dark'),
        ('ripple-checkbox.primary', '#5F11E8', 'color', '涟漪复选框主色 --c-primary（Shoh2008）', k_pri, 'all'),
        ('ripple-checkbox.t-base', 0.4, 's', '复选框选中描边基准时长 --t-base（Shoh2008）', k_tb, 'all'),
        ('ripple-checkbox.t-fast', 0.2, 's', '复选框取消勾选快速退场时长 --t-fast（Shoh2008）', k_tf, 'all'),
        ('ripple-checkbox.e-out', [0.11, 0.29, 0.18, 0.98], 'cubic-bezier', '复选框描边与涟漪减速曲线 --e-out（Shoh2008）', k_eo, 'all'),
        ('tooltip.background', '#22d3ee', 'color', '弹性气泡提示局部 --background 青色（elijahgummer）', p_bg, 'all'),
        ('tooltip.overshoot-easing', [0.68, -0.55, 0.27, 1.55], 'cubic-bezier', '弹性气泡回拉过冲曲线（elijahgummer）', p_tr, 'all'),
        ('chase-loader.size', 30, 'px', '双色块追逐加载器单块边长 --size（satyamchaudharydev）', l_sz, 'all'),
        ('pattern-tile.unit', 75, 'px', '纯 CSS 锥形渐变平铺图案基本单元格 --s（csemszepp）', s_pat_s, 'all'),
    ]
    for name, val, unit, use, ref_item, theme in tok_rows:
        token(p, name, val, unit, use, ref_item, theme=theme, origin='original-definition')

    # 6 representative components
    component(
        p,
        'pushable-3d-button',
        '3D 立体按压按钮',
        [b_root, b_shadow, b_edge, b_front, b_hover, b_active, b_focus],
        use='需要强烈物理按压反馈的主操作触发按钮（来源 Buttons/cssbuttons-io_evil-monkey-41.html，作者 cssbuttons-io）。',
        structure='原生 <button> 内顺序叠放三层 <span>：底层 .shadow（绝对投影）、中层 .edge（弧面深色底座）、顶层 .front（相对定位撑起盒模型的盖板层）。',
        parameters='三层圆角 12px；.front 内距 12px 27px、字号 1.1rem、底色 hsl(345deg 100% 47%)、初始 translateY(-4px)；.shadow 初始 translateY(2px)、色值 25% 黑；outline-offset 4px。',
        states='静止（-4px/2px，松手回弹 600ms）；悬停（亮度 110%、顶面预抬至 -6px、阴影 4px，250ms 过冲）；按压（-2px/1px，34ms）；键盘焦点保留轮廓而鼠标点击隐藏。未定义 disabled 态。',
        api='复用原生 <button> 的点击/提交/键盘 Enter & Space 事件与 type/disabled 属性；无 JS 状态接口。',
        behavior='三层位移纯靠 CSS 状态伪类切换，节点常驻不卸载，中途松手无缝反向；touch-action: manipulation 避免双击缩放延迟。',
        migration='必须移除顶层裸标签 button { 选择器污染，改为专属根类或 Shadow DOM；以宿主 HSL 色阶派生三层色彩；补充 :disabled 压平态与 prefers-reduced-motion 降级。',
        example='<button type="button" class="pushable-btn"><span class="shadow"></span><span class="edge"></span><span class="front">Click me</span></button>',
        avoid='密集工具栏图标按钮、行内文字链接、上方无 6px 溢出余量的紧凑表格单元格。',
        related=[PID + '.animation.pushable-depth-press'],
    )
    component(
        p,
        'bubble-icon-toggle',
        '胶囊图标弹性切换开关',
        [t_w, t_bg, t_tr, t_dia, t_inp, t_eff, t_chk, t_cir],
        use='以颜色、滑块位移、拖尾短线和内部叉号/对勾双图标互换表达二态偏好（来源 Toggle-switches/Galahhad_modern-quail-75.html，作者 Galahhad）。',
        structure='<label class="switch"> 包裹隐藏 <input type="checkbox"> 与兄弟 .slider；.slider 含 ::before 拖尾短条和 .circle 圆形滑块，其内叠放 .cross 与 .checkmark 两枚内联 SVG。',
        parameters='18 个局部自定义属性：--switch-width 46px、--switch-height 24px、--circle-diameter 18px、偏移 calc((24-18)/2)=3px、圆角 999px；关闭灰 rgb(131,131,131)、开启绿 rgb(0,218,80)；图标 6px/10px。',
        states='未选中（左端 3px，显示叉号）；选中 :checked（右端、绿底、对勾弹至 scale(1)、投影镜像）。源码缺失 :hover、:focus-visible 与 :disabled 态。',
        api='原生 <input type="checkbox"> 持有布尔 checked 状态与 change 事件；覆写局部 --* 变量即可换肤与缩放。',
        behavior='切换 :checked 在 200ms 内同步驱动底色、滑块、图标与拖尾四条轨道；前三者带弹性过冲，拖尾条走 ease-in-out 形成微妙滞后感。',
        migration='必改无障碍：将 display:none 改为视觉隐藏 .sr-only 并加 role="switch" 与 :focus-visible 外环；将 .slider/.circle 改加命名空间并将 left 过渡改为 transform: translateX() 避免重排；装饰 SVG 加 aria-hidden="true"。',
        example='<label class="u-switch"><input type="checkbox" role="switch" class="sr-only"><span class="u-slider"><span class="u-circle">...</span></span></label>',
        avoid='三态 indeterminate 选择、需要跟手拖拽的原生移动开关、复杂异步确认态。',
        related=[PID + '.animation.bubble-toggle-overshoot'],
    )
    component(
        p,
        'wave-label-input',
        '波浪浮动标签输入框',
        [i_idx, i_base, i_delay, i_act, i_bar, i_exp],
        use='聚焦或有值时通过逐字波浪上浮标签与中心展开下划线强化输入引导（来源 Inputs/AbanoubMagdy1_afraid-yak-99.html，作者 AbanoubMagdy1）。',
        structure='.wave-group 内顺序放置 <input required>、下划线承载 <span class="bar"> 与 <label>，标签将每个字符拆分为带内联 --index 的 <span class="label-char">。',
        parameters='宽 200px、输入字号 16px、底线 1px solid #515151；初始标签 18px #999，激活态 translateY(-20px) 14px #5264AE；字符错峰 calc(var(--index)*0.05s)，过渡 0.2s ease；高亮条高 2px 双向各扩 50%。',
        states='静止空值；聚焦（字符波浪上浮 + 底线双向展开）；失焦有值 :valid（底线收回，标签常驻顶部）。缺失 :invalid、:disabled 与焦点环。',
        api='原生 <input> 值与表单事件；通过 HTML 内联 CSS 变量 --index 传入字符序号。',
        behavior=':focus 与 :valid 借通用兄弟选择器 ~ 驱动下划线与字符；失焦后若为空则字符按原延迟回落。',
        migration='非必填字段改用 placeholder=" " + :not(:placeholder-shown)；给拆分字符加 aria-hidden="true" 并另配 sr-only 完整 label 防止读屏逐字拼读；改用 transform scale 替代 font-size/width 动画消除重排，顶部预留 20px 空间。',
        example='<div class="wave-group"><input id="f1" placeholder=" " class="input"><span class="bar"></span><label for="f1" class="label"><span class="sr-only">Name</span><span aria-hidden="true" class="label-char" style="--index:0">N</span>...</label></div>',
        avoid='超过 12 字符的长标签（累计延迟过长）、需要常驻 placeholder 格式示例的日期/编号字段。',
        related=[PID + '.animation.wave-label-underline-reveal'],
    )
    component(
        p,
        'flip-3d-card',
        '双面 3D 翻转卡片',
        [c_persp, c_3d, c_hov, c_bf, c_back],
        use='在有限面积内承载正面摘要与背面详情双层内容（来源 Cards/joe-watson-sbf_little-goat-24.html，作者 joe-watson-sbf）。',
        structure='透视外框 .flip-card → 3D 旋转容器 .flip-card-inner（preserve-3d）→ 绝对重叠的 .flip-card-front 与预旋转 180° 的 .flip-card-back。',
        parameters='原固定尺寸 190px×254px、perspective 1000px、圆角 1rem、1px coral 描边、投影 0 8px 14px rgba(0,0,0,.2)；翻转过渡 transform 0.8s；两面 backface-visibility: hidden。',
        states='静止 0deg 显正面；悬停外框 180deg 显背面。缺失键盘触发、点击切换、背面焦点隔离与减动降级。',
        api='纯展示悬停驱动；迁移后宜改为受控 data-flipped 布尔态并绑定按钮切换。',
        behavior='悬停检测挂在静止外框 .flip-card 而非旋转中内层，避免侧转脱焦抖动；中途移出平滑反转向 0deg。',
        migration='增加按钮点击/键盘翻转态以支持触屏和键盘；隐藏面设置 inert 防止 Tab 落入背面；解除 .title 全局类冲突和固定 px 尺寸；减动偏好下退化为透明度淡入淡出。',
        example='<div class="u-flip-card" data-flipped="false"><div class="u-flip-card-inner"><div class="u-flip-card-front">...</div><div class="u-flip-card-back" inert>...</div></div></div>',
        avoid='内含滚动区/表单录入的卡片、需要直接划选复制对比的资料表。',
        related=[PID + '.animation.card-3d-y-flip'],
    )
    component(
        p,
        'svg-ripple-checkbox',
        'SVG 描边涟漪复选框',
        [k_pri, k_eo, k_vh, k_dash, k_rip, k_draw, k_foc, k_kf],
        use='保留键盘可访问性并提供精致 SVG 描边与扩散波纹的多选框（来源 Checkboxes/Shoh2008_perfect-mouse-3.html，作者 Shoh2008）。',
        structure='.checkbox-wrapper-33 → <label> 内放 .visuallyhidden 原生 <input type="checkbox">、.checkbox__symbol（含 aria-hidden="true" 的 28×28 SVG 折线与 :after 波纹）及文本。',
        parameters='10 个局部变量：--c-primary #5F11E8、--t-base 0.4s、--t-fast 0.2s、--e-out cubic-bezier(.11,.29,.18,.98)；选框 1.5em×1.5em、圆角 0.1em；勾号 stroke-dasharray 30px,31px / dashoffset 31px→0px；波纹终态 scale(20)。',
        states='未选；选中（0.4s 绘勾 + 1.5s 波纹）；取消（0.2s ease-in 快擦）；聚焦（0.25em 柔光环）。缺失 :hover、:disabled 与 indeterminate 态。',
        api='原生 <input type="checkbox"> 状态与 change 事件；覆写 10 个自定义属性即可调整色板与节奏。',
        behavior='进场慢画（400ms）与退场快擦（200ms）形成非对称反馈；波纹仅在进入选中态播一次。',
        migration='保留其稀缺的 .visuallyhidden 与 aria-hidden="true" 基线；将 :focus 细化为 :focus-visible、将 <p> 改 <span> 满足 label 规范；在紧凑容器中将 scale(20) 收缩至 scale(8) 防裁切，并补 prefers-reduced-motion 与 :disabled。',
        example='<div class="checkbox-wrapper-33"><label class="checkbox"><input type="checkbox" class="checkbox__trigger visuallyhidden"><span class="checkbox__symbol"><svg viewBox="0 0 28 28" class="icon-checkbox" aria-hidden="true"><path d="M4 14l8 7L24 7"/></svg></span><span class="checkbox__textwrapper">Agree</span></label></div>',
        avoid='树形半选父节点（需加横线路径）、数百行同时全选的大表格。',
        related=[PID + '.animation.checkbox-stroke-ripple'],
    )
    component(
        p,
        'elastic-popup-tooltip',
        '弹性弹出气泡提示',
        [p_bg, p_init, p_tr, p_hov],
        use='为按钮或术语标签提供回拉过冲弹性跃出的简短提示气泡（来源 Tooltips/elijahgummer_slimy-bobcat-84.html，作者 elijahgummer）。',
        structure='相对定位 .tooltip-container 内含绝对定位气泡 <span class="tooltip"> 与触发标签 <span class="text">。',
        parameters='--background #22d3ee；容器 17px、内距 0.7em 1.8em；气泡 14px、宽 120%、圆角 0.3em、white-space: nowrap；初始 top 100% / translateY(-10%) / opacity 0 / pointer-events none；悬停 top -100% / opacity 1；过渡 0.3s cubic-bezier(0.68,-0.55,0.27,1.55)。',
        states='静止隐藏且不阻挡点击；悬停向上弹至正上方显示。缺失 :focus-within、role="tooltip"、Escape 关闭与防碰边翻转。',
        api='静态文本与 :hover 触发；通过 --background 变量统一定制主色。',
        behavior='因曲线 y1=-0.55、y2=1.55，气泡先微沉蓄力再过顶回弹就位；移出指针原路弹回并立即禁交互。',
        migration='触发器改为原生 <button> 并通过 aria-describedby 关联 role="tooltip"，增加 :focus-within 与 Esc 关闭；将 top 与 transition:all 改为固定 bottom 配合纯 transform/opacity 消除布局重排；长文案移除 nowrap。',
        example='<span class="u-tooltip-wrap"><button aria-describedby="tip1">Hover me</button><span id="tip1" role="tooltip" class="u-tooltip">Short hint</span></span>',
        avoid='富交互 Popover、多段长文、靠近 overflow:hidden 容器顶边且无 Portal 的场景。',
        related=[PID + '.animation.tooltip-elastic-popup'],
    )

    # 7 representative pure CSS animations
    animation(
        p,
        'pushable-depth-press',
        '3D 按钮三层非对称抬升与瞬时按压',
        'press-feedback',
        [b_shadow, b_front, b_hover, b_active, b_sh_hov, b_sh_act],
        effect='悬停时顶面弹性预抬且阴影拉开、亮度提升；按下在 34ms 内极速压扁贴近底座；松手以 600ms 柔缓回弹归位。',
        trigger='指针 :hover 与 :active 状态切换（以及键盘按住激活态）。',
        start={'front_translate_y_px': -4, 'shadow_translate_y_px': 2, 'brightness_pct': 100},
        end={
            'hover_front_translate_y_px': -6,
            'hover_shadow_translate_y_px': 4,
            'hover_brightness_pct': 110,
            'active_front_translate_y_px': -2,
            'active_shadow_translate_y_px': 1,
        },
        timing={
            'duration_ms': {'release': 600, 'hover': 250, 'press': 34, 'filter': 250},
            'delay_ms': None,
            'easing': {
                'release': {'type': 'cubic-bezier', 'parameters': [0.3, 0.7, 0.4, 1]},
                'hover': {'type': 'cubic-bezier', 'parameters': [0.3, 0.7, 0.4, 1.5]},
                'press': 'css-default-ease',
            },
            'spring': None,
            'repeat': False,
        },
        properties={'front_y_range_px': [-6, -2], 'shadow_y_range_px': [1, 4], 'border_radius_px': 12, 'will_change': 'transform'},
        mechanism='通过为默认态、:hover 与 :active 分别覆写 transition，解耦三段手感：悬停走 250ms 过冲曲线（y2=1.5）制造轻弹预备；按下切 34ms（约 2 帧@60Hz）消除迟滞；松手走 600ms 无过冲缓出归位。.edge 静止，立体厚度由 .front 与 .shadow 反向 Y 位移差形成。',
        interrupt='三层节点常驻，CSS Transition 在任意中间帧切换悬停/按压均从当前插值位置平滑折返。',
        accessibility='button:focus:not(:focus-visible) 保留键盘轮廓且隐藏鼠标点击框；未含 prefers-reduced-motion，迁移须补减动降级。',
        performance='顶面与阴影仅过渡 transform 并声明 will-change: transform，合成友好；父按钮过渡 filter: brightness(110%) 在大批量实例时需关注升层开销。',
        use='主 CTA 按钮、确认提交、实体按键隐喻。',
        avoid='高频密集工具栏或无纵向溢出余量的紧凑单元格。',
    )
    animation(
        p,
        'bubble-toggle-overshoot',
        '胶囊开关弹性过冲滑移与双图标互换',
        'state-toggle',
        [t_w, t_tr, t_eff, t_chk, t_cir],
        effect='选中时轨道灰转绿，圆形滑块带弹性过冲右移并镜像投影，拖尾短条同步滑动，内部叉号缩至 0、对勾弹至 1。',
        trigger='<input type="checkbox"> 的 :checked 状态切换。',
        start={'checked': False, 'bg': 'rgb(131, 131, 131)', 'circle_left_px': 3, 'cross_scale': 1, 'checkmark_scale': 0},
        end={'checked': True, 'bg': 'rgb(0, 218, 80)', 'circle_left_px': 25, 'cross_scale': 0, 'checkmark_scale': 1},
        timing={
            'duration_ms': {'switch': 200, 'circle': 200, 'icon': 200, 'effect_line': 200},
            'delay_ms': None,
            'easing': {
                'primary': {'type': 'cubic-bezier', 'parameters': [0.27, 0.2, 0.25, 1.51]},
                'effect_line': 'ease-in-out',
            },
            'spring': None,
            'repeat': False,
        },
        properties={'switch_width_px': 46, 'switch_height_px': 24, 'circle_diameter_px': 18, 'offset_px': 3, 'border_radius_px': 999},
        mechanism='利用 :checked + .slider 同步驱动四轨：底色、滑块 left 与双图标 scale 共享 200ms 过冲曲线（y2=1.51），拖尾伪元素走 200ms ease-in-out，在终点附近形成“圆球微弹超前、拖尾追上”的气泡质感。',
        interrupt='原生 :checked 瞬切，CSS Transition 实时反转未完成轨道，高频连点不失步。',
        accessibility='原片段用 display:none 隐藏 checkbox 会导致键盘不可达，且无 prefers-reduced-motion；迁移必须改为视觉隐藏 + role="switch" + 焦点环 + 减动归零。',
        performance='图标 scale 属合成层，但滑块与拖尾条用 left 与 transition:all 会逐帧触发布局重排；迁移建议改为 transform: translateX(22px)。',
        use='设置面板二态功能开关。',
        avoid='三态选择、跟手拖拽开关或未改 transform 前的密集大表格批量切换。',
    )
    animation(
        p,
        'wave-label-underline-reveal',
        '逐字波浪浮动标签与中心双向展开下划线',
        'focus-reveal',
        [i_idx, i_delay, i_act, i_bar, i_exp],
        effect='聚焦时标签各字符按 50ms 级联上浮 20px 并缩字变蓝，同时 2px 底线自中点向两侧对称展开至满宽。',
        trigger='.input:focus（上浮+下划线）与 .input:valid（失焦保持标签高位）。',
        start={'label_translate_y_px': 0, 'label_font_size_px': 18, 'label_color': '#999', 'bar_half_width_pct': 0},
        end={'label_translate_y_px': -20, 'label_font_size_px': 14, 'label_color': '#5264AE', 'bar_half_width_pct': 50},
        timing={
            'duration_ms': {'char': 200, 'bar': 200},
            'delay_ms': {'char_step': 50},
            'easing': 'ease',
            'spring': None,
            'repeat': False,
        },
        properties={'input_width_px': 200, 'bar_height_px': 2, 'char_count_sample': 4, 'max_sample_stagger_ms': 150},
        mechanism='通用兄弟组合器 ~ 将 input 伪类映射至 .bar 与 .label-char。内联 --index 乘 0.05s 零 JS 生成字符波浪；.bar:before(left:50%) 与 :after(right:50%) 同步将 width 从 0 扩至 50% 拼成中心展开底线。',
        interrupt='快速失焦时各字符退场仍带原延迟，末尾字符滞后回落；生产若希望退场利落可将常态 delay 置 0s。',
        accessibility='源码清除 outline:none 且拆字干扰读屏；生产须保留焦点提示、拆分节点设 aria-hidden 并配完整 sr-only 标签，减动下归零延迟。',
        performance='原实现过渡 font-size 与 width 且写 transition:all 会触发重排；迁移推荐改为 transform scale + scaleX 零重排实现。',
        use='短标题（≤8 字符）单行登录或表单字段。',
        avoid='长标签、多行文本域或未改 :not(:placeholder-shown) 的非必填字段。',
    )
    animation(
        p,
        'card-3d-y-flip',
        '3D 透视 Y 轴 180° 双面翻转',
        '3d-transition',
        [c_persp, c_dur, c_3d, c_hov, c_bf, c_back],
        effect='在 1000px 透视空间内，悬停卡片令双面容器 800ms 绕 Y 轴旋转 180°，过 90° 切换显露背面。',
        trigger='指针悬停静止外框 .flip-card:hover。',
        start={'rotate_y_deg': 0, 'visible_face': 'front'},
        end={'rotate_y_deg': 180, 'visible_face': 'back'},
        timing={'duration_ms': 800, 'delay_ms': None, 'easing': 'css-default-ease', 'spring': None, 'repeat': False},
        properties={'perspective_px': 1000, 'card_width_px': 190, 'card_height_px': 254, 'transform_style': 'preserve-3d', 'backface_visibility': 'hidden'},
        mechanism='外框静止承接 hover 与 1000px 视距，内层开启 preserve-3d 旋转 rotateY(180deg)，两面设 backface-visibility:hidden 且背面预旋 180°，转正后文字不镜像。',
        interrupt='因 hover 挂在外框，翻转中途移出指针直接从当前角度反转回 0deg，不发生边缘反复脱焦。',
        accessibility='纯 :hover 无法键盘或触屏访问，大角度 3D 翻转对晕动敏感者不友好；迁移须增按钮触发、背面 inert 及减动淡入淡出替代。',
        performance='仅过渡 transform: rotateY()，合成友好；多卡同屏长期维持 preserve-3d 与大投影需留意显存占用。',
        use='闪卡记忆、双面摘要与说明揭晓卡。',
        avoid='需长期操作背面表单或划选复制文字的业务卡片。',
    )
    animation(
        p,
        'checkbox-stroke-ripple',
        '非对称 SVG 路径描边与波纹扩散',
        'selection-feedback',
        [k_pri, k_tb, k_tf, k_eo, k_dash, k_rip, k_draw, k_kf],
        effect='勾选时 SVG 勾号 400ms 平滑绘出且中心爆出 1.5s 扩散至 20 倍的淡出波纹；取消时勾号 200ms 快速擦除。',
        trigger='隐藏原生 <input type="checkbox"> 的 :checked 状态切换。',
        start={'checked': False, 'stroke_dashoffset_px': 31, 'ripple_scale': 0, 'ripple_opacity': 0},
        end={'checked': True, 'stroke_dashoffset_px': 0, 'ripple_scale': 20, 'ripple_opacity': 0},
        timing={
            'duration_ms': {'stroke_check': 400, 'stroke_uncheck': 200, 'ripple': 1500, 'focus_shadow': 400},
            'delay_ms': None,
            'easing': {
                'check_and_ripple': {'type': 'cubic-bezier', 'parameters': [0.11, 0.29, 0.18, 0.98]},
                'uncheck': 'ease-in',
            },
            'spring': None,
            'repeat': False,
        },
        properties={'stroke_dasharray_px': [30, 31], 'stroke_width': 3, 'ripple_end_scale': 20, 'focus_ring_em': 0.25},
        mechanism='双轨协同：SVG 路径借 dasharray 30px,31px 与 dashoffset 31px→0px 实现进场 0.4s 慢画、退场 0.2s 快擦；:checked + .checkbox__symbol:after 挂载单次 1.5s @keyframes ripple-33 零额外节点生成波纹。',
        interrupt='描边由 Transition 驱动可即时反向；取消勾选移除动画名使波纹立即中止，再次勾选重新播。',
        accessibility='全仓少数自带 .visuallyhidden、aria-hidden="true" 与 :focus 光环的优良实现；迁移只需补充 prefers-reduced-motion 与 :focus-visible。',
        performance='波纹仅动画化 scale/opacity，但 scale(20) 扩大临时图层边界；SVG dashoffset 触发微小 1em 区域矢量重绘，单控件极轻，千行全选需节制。',
        use='表单勾选、待办打勾、条款同意。',
        avoid='千行数据表同帧全选批量播放 scale(20) 波纹。',
    )
    animation(
        p,
        'tooltip-elastic-popup',
        '回拉过冲弹性气泡弹出',
        'overlay-reveal',
        [p_bg, p_init, p_tr, p_hov],
        effect='悬停触发器时气泡先微沉蓄力，再以 300ms 弹性过冲跃至正上方并淡入，离开时原路弹回。',
        trigger='指针悬停 .tooltip-container:hover。',
        start={'top_pct': 100, 'translate_y_pct': -10, 'opacity': 0, 'pointer_events': 'none'},
        end={'top_pct': -100, 'translate_y_pct': 0, 'opacity': 1, 'pointer_events': 'auto'},
        timing={
            'duration_ms': 300,
            'delay_ms': None,
            'easing': {'type': 'cubic-bezier', 'parameters': [0.68, -0.55, 0.27, 1.55]},
            'spring': None,
            'repeat': False,
        },
        properties={'translate_x_pct': -50, 'width_pct': 120, 'border_radius_em': 0.3},
        mechanism='采用 easeInOutBack 曲线（y1=-0.55 反冲预备，y2=1.55 越界回弹），0.3s 内同步插值 top、transform 与 opacity；隐藏态 pointer-events:none 防遮挡。',
        interrupt='CSS Transition 中途移出即刻反向回缩；若指针在气泡跨越间隙瞬间移入可能闪烁。',
        accessibility='仅绑定 :hover，缺 role="tooltip"、aria-describedby、:focus-within 与减动降级；回拉过冲对晕动敏感者较强，减动下应切纯淡入。',
        performance='过渡 transition:all 与 top 布局属性逐帧触发重排，且越界曲线会使 opacity 被钳制；迁移应拆轨为纯 transform + 独立 ease opacity。',
        use='活泼风格图标说明、轻量展示页提示。',
        avoid='高频效率表格（过冲干扰视线）或含交互按钮的复杂 Popover。',
    )
    animation(
        p,
        'dual-block-chase-loader',
        '双色块对角追逐四象限加载器',
        'loading-indicator',
        [l_sz, l_clr, l_up, l_dn, l_kfd, l_kfu],
        effect='两个 30px 互补色块对角排布，以 2.4s 周期沿正方形四边步进互换位置，每象限末端带柔和过冲弹停。',
        trigger='元素挂载自动无限循环（纯 CSS @keyframes infinite）。',
        start={'before_translate_pct': [0, 0], 'after_translate_pct': [0, 0]},
        end={'cycle_waypoints_pct': [[0, 0], [100, 0], [100, 100], [0, 100], [0, 0]]},
        timing={
            'duration_ms': 2400,
            'delay_ms': None,
            'easing': {'type': 'cubic-bezier', 'parameters': [0, 0, 0.24, 1.21]},
            'spring': None,
            'repeat': 'infinite',
        },
        properties={'block_size_px': 30, 'container_size_px': 100, 'step_interval_pct': 25, 'first_block_color': '#005bba', 'second_block_color': '#fed500'},
        mechanism='单空节点 .spinner 借 ::before 与 ::after 生成对角双色块，@keyframes up 与 down 在 0%/25%/50%/75%/100% 反向执行 ±100% 平移；因过冲曲线作用于每对相邻关键帧之间，每个 600ms 步进末端都会独立回弹停顿。',
        interrupt='无中断状态机；加载完毕卸载 DOM 或隐藏即停止，平滑离场需外层容器淡出。',
        accessibility='空 div 缺乏读屏语义且无限循环无减动分支；生产须补 role="status"、sr-only 文案及 prefers-reduced-motion 静态/低频降级。',
        performance='100% 仅动画化百分比 transform，零重排零重绘，属轻量合成层动画；不可见或离屏时务必暂停或卸载。',
        use='全屏或卡片级不确定时长加载占位。',
        avoid='确定进度百分比任务或未缩放容器的极小行内按钮。',
    )
    return p
