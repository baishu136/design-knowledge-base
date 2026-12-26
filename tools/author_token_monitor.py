"""Pinned-source research data for Token Monitor (Javis603/token-monitor). Read-only analysis."""
from build import project, doc, token, source, dump, component, animation

PID = 'token-monitor'
SHA = '3b2f86ce0143827fde93683bbb5ed8d81727efe7'
REPO = 'https://github.com/Javis603/token-monitor'
BASE = 'projects/token-monitor/'
SCAN_DATE = '2026-12-26'
LICENSE = 'MIT (desktop app & core modules; excludes third-party vendor logos, Basil CC-BY-4.0 icon, and site/ Commons Clause hero assets)'


def build_project():
    p = project(
        PID,
        'source-repositories/token-monitor-' + SHA[:12],
        REPO,
        SHA,
        '0.114.0',
        ['macOS', 'Windows', 'Linux'],
        [
            'Electron 45.8.2',
            'Node >=22.22.0',
            'Vanilla HTML/CSS/JS (zero UI framework)',
            'Web Animations API',
            'CSS Popover & Anchor Positioning',
            'Canvas 2D & SVG Filters',
            'koffi FFI (macOS Liquid Glass / Win32)',
            'Windows Direct2D HostBackdrop (C#/.NET)',
        ],
        '本地优先多形态 AI Token 与成本监控桌面应用：零前端框架手工渲染，围绕主悬浮小组件、宽屏 Dashboard、贴边凹弧 Edge Dock、macOS 灵动刘海 Notch 与悬浮气泡共享去色相光学玻璃语言、tabular-nums 零抖动数字体系与闭式解析弹簧引擎。',
        dict(
            electron=['src/electron'],
            renderer=['src/electron/renderer'],
            shared=['src/shared'],
            windows_dock=['src/windows-dock'],
            native_macos=['native/macos'],
            plugins=['plugins'],
            docs=['docs'],
        ),
    )
    p.update(
        license=LICENSE,
        analysis_date=SCAN_DATE,
        legal=(
            '主仓库根目录 LICENSE 为 MIT License（Copyright (c) 2026 Javis），worker/、leaderboard/ 与内置插件主体同样采用 MIT。'
            '须严格区分以下第三方与子项目边界：'
            '① plugins/model-intelligence/LICENSE 另含 Copyright (c) 2025 models.dev (catalog names and pricing)；'
            '② src/electron/renderer/icons/THIRD_PARTY_NOTICES.md 列出 Lucide（ISC/MIT）、Tabler/Octicons/T3 Code（MIT）及 Basil Icons 的 actions/zap.svg（CC-BY-4.0，复用须署名并说明改动）；'
            '③ 独立官网子项目 site/THIRD_PARTY_NOTICES.md 中的 hero-rays.webp / hero-rays-mobile.webp 采用 MIT + Commons Clause License Condition v1.0（禁止作为组件出售、再许可或移植分发），绝不可混入桌面 MIT 资产；'
            '④ assets/icons/ 与 vendorPresentation.js 收录 70+ 第三方 AI 厂商标志与配色，商标权归原权利人所有；'
            '⑤ 7 组 @font-face 仅通过 local() 引用本机字体，tokscale 二进制按需外部下载。本知识库不复制、不分发任何上游图标、图片或二进制文件。'
        ),
        scan_extensions=['.js', '.mjs', '.cjs', '.mts', '.ts', '.css', '.html', '.cs', '.swift', '.md'],
        extra_patterns={
            'tm-motion': r'springState|CARD_SPRING|NOTCH_SPRINGS|Element\.animate|\.animate\(|@keyframes|@starting-style|backdrop-filter|feGaussianBlur|prefers-reduced-motion|data-reduce-motion|cubic-bezier|tabular-nums|position-area'
        },
        omit_source_text=True,
        initial_review=dict(
            branch='main',
            commit=SHA,
            commit_date='2026-12-26T06:49:46Z',
            verified_blobs=2439,
            archive_sha256='3a1be49996edaa9fcc241ab320ce51d70adfbd6a36b9230dddaa21e5993923c2',
            notes='首次建档即以固定提交按 Git 树校验全部 2,439 个文件；解析弹簧动态时长与未显式传入 WAAPI easing 的轨道严格保持 null。',
        ),
        metadata=dict(
            name='Token Monitor',
            version_source='package.json (0.114.0; leaderboard/package.json 0.1.0; site/ private marketing web)',
            priority_modules=[
                'src/electron/renderer/styles.css',
                'src/electron/renderer/themePresets.js',
                'src/electron/tokenNumberAnimation.js',
                'src/electron/edgeDock/geometry.js',
                'src/electron/notch/controller.js',
                'src/electron/cardSpring.js',
                'src/electron/renderer/selectControl.js',
                'src/electron/renderer/liveRateCard.js',
                'src/electron/renderer/overlayScrollbar.js',
                'src/electron/renderer/contentBlur.js',
                'src/electron/renderer/breakdownMotion.js',
                'src/electron/renderer/dashboard/topologyBeams.js',
                'src/electron/renderer/overflowText.js',
            ],
            not_portable=[
                'macOS koffi + AppKit / CoreGraphics 原生桥接（macLiquidGlass.js、macVibrancyMask.js、macHaptics.js、macNativeWave.js、macProgressiveBlur.js、macScrollGesture.js）强绑定 Darwin/macOS ABI',
                'Windows Direct2D COM 虚表与 WinRT HostBackdropBrush 辅助进程（src/windows-dock/DockBackdrop.cs）及 WM_MOUSEACTIVATE 非激活输入钩子（windowsNonActivatingInput.js）强绑定 Win32/Win11',
                '独立原生扩展与非桌面子工程（native/macos SwiftUI WidgetKit、src/agent/tui Ink、site/ React 官网含 Commons Clause 光效资产、worker/leaderboard Cloudflare Worker）不得与桌面设计语言混写',
            ],
        ),
        boundary=(
            '覆盖 Token Monitor Electron 桌面主线（v0.114.0）设计语言、32 条源码确认 Token、6 个高价值 UI 组件与 7 组标志性动画/数据可视化动效；'
            '凡动态弹簧时长或未显式传入 WAAPI easing 的字段均严格标 null。'
            '3D 活跃天际线（activitySkyline3d.js）、WebGL 年度粒子回顾（recap/engine.js）、首次引导 Onboarding 与原生 SwiftUI WidgetKit 保留在 BACKLOG。'
            '未安装依赖或运行 Electron 实机，全部源码条目为 source-verified；HTML 演示为独立零依赖 Web 重写。'
        ),
    )

    dump(
        BASE + 'references/acquisition.json',
        dict(
            schema_version='1.0',
            project=PID,
            repository=REPO,
            branch='main',
            commit=SHA,
            commit_date='2026-12-26T06:49:46Z',
            license='MIT',
            method='GitHub codeload ZIP pinned by full commit SHA',
            archive_url='https://codeload.github.com/Javis603/token-monitor/zip/' + SHA,
            archive_bytes=53224930,
            archive_sha256='3a1be49996edaa9fcc241ab320ce51d70adfbd6a36b9230dddaa21e5993923c2',
            snapshot_dir='source-repositories/token-monitor-' + SHA[:12],
            total_blobs=2439,
            verified_blobs=2439,
            tree_truncated=False,
            read_only_verified=True,
        ),
    )

    def ref(path, symbol, needle):
        return source(p, path, symbol, needle)

    S = 'src/electron/renderer/styles.css'
    TP = 'src/electron/renderer/themePresets.js'
    FS = 'src/shared/fontSettings.js'
    DC = 'src/electron/renderer/dashboard/dashboard.css'
    EDG = 'src/electron/edgeDock/geometry.js'
    EDC = 'src/electron/edgeDock/controller.js'
    EDS = 'src/electron/renderer/edgeDock/shapes.js'
    EDD = 'src/electron/renderer/edgeDock/dock.css'
    NG = 'src/electron/notch/geometry.js'
    NC = 'src/electron/notch/controller.js'
    NR = 'src/electron/renderer/notch/renderer.js'
    NCSS = 'src/electron/renderer/notch/notch.css'
    CS = 'src/electron/cardSpring.js'
    CM = 'src/electron/cardMotion.js'
    CW = 'src/electron/cardWindow.js'
    CSW = 'src/electron/renderer/cardSwitch.js'
    SC = 'src/electron/renderer/selectControl.js'
    LR = 'src/electron/renderer/liveRateCard.js'
    OSB = 'src/electron/renderer/overlayScrollbar.js'
    CB = 'src/electron/renderer/contentBlur.js'
    TNA = 'src/electron/tokenNumberAnimation.js'
    RNM = 'src/electron/renderer/rowNumberMotion.js'
    BRP = 'src/electron/renderer/breakdownRenderPolicy.js'
    BM = 'src/electron/renderer/breakdownMotion.js'
    TB = 'src/electron/renderer/dashboard/topologyBeams.js'
    OT = 'src/electron/renderer/overflowText.js'
    MP = 'src/electron/motionPreference.js'
    MAIN = 'src/electron/main.js'
    DOC_ARCH = 'docs/architecture/desktop.md'

    # 32 source-verified tokens
    token_rows = [
        ('color.surface.glass-rgb.default', '48, 52, 56', 'rgb-triplet', 'Classic 默认深色玻璃底色 RGB（对应 #303438）', S, ':root --glass-rgb', '--glass-rgb: 48, 52, 56;', 'dark'),
        ('color.surface.glass-alpha.default', 0.68, 'ratio', '主悬浮小组件默认玻璃不透明度', S, ':root --glass-alpha', '--glass-alpha: 0.68;', 'all'),
        ('color.text.primary.default', '#eef5fb', 'hex', 'Classic 默认主前景色', S, ':root --text', '--text: #eef5fb;', 'dark'),
        ('color.text.muted.default', '#a3adbb', 'hex', 'Classic 默认次级弱化文本色', S, ':root --muted', '--muted: #a3adbb;', 'dark'),
        ('color.text.readable-muted', 'color-mix(in srgb, var(--muted) 78%, var(--text))', 'css-color', '混合 22% 主文本提升对比度的可读辅助文本色', S, ':root --readable-muted', '--readable-muted: color-mix(in srgb, var(--muted) 78%, var(--text));', 'all'),
        ('color.accent.default', '#b7ead4', 'hex', 'Classic 默认薄荷绿互动强调色', S, ':root --accent', '--accent: #b7ead4;', 'dark'),
        ('color.semantic.success.dark', '#b7ead4', 'hex', '深底语义成功/实时活跃状态色（独立于自定义 accent）', S, ':root --success', '--success: #b7ead4;', 'dark'),
        ('color.semantic.success.light', '#18794e', 'hex', '浅底自动切换的高对比深绿语义成功色', TP, 'LIGHT_SUCCESS', "const LIGHT_SUCCESS = '#18794e';", 'light'),
        ('color.semantic.info-blue', 'rgb(115, 189, 245)', 'rgb', '信息状态蓝与默认图表主色（独立于自定义图表色）', S, ':root --blue-rgb', '--blue-rgb: 115, 189, 245;', 'all'),
        ('color.semantic.warning-orange', '#f4a073', 'hex', '低配额预警、等待输入徽章与表单无效边框色', S, ':root --orange', '--orange: #f4a073;', 'all'),
        ('color.semantic.caution-yellow', '#f1d973', 'hex', '谨慎提醒、上下文告警与刘海等待提示色', S, ':root --yellow', '--yellow: #f1d973;', 'all'),
        ('color.semantic.critical-red', '#f47788', 'hex', '配额告急、刷新错误与严重告警色', S, ':root --red', '--red: #f47788;', 'all'),
        ('color.preset.light.palette', 'bg:#ffffff / text:#1f1e1c / muted:#54524e / accent:#1f1e1c', 'palette', '去色相浅色主题预设（避免 Liquid Glass 放大暖色调偏色）', TP, 'THEME_PRESETS[light]', "colors: { accent: '#1f1e1c', chart: DEFAULT_THEME.chart, bg: '#ffffff', text: '#1f1e1c', muted: '#54524e' },", 'light'),
        ('color.preset.dark.palette', 'bg:#121212 / text:#ecebe8 / muted:#a3a19f / accent:#ecebe8', 'palette', '去色相纯黑主题预设（卡片 panel #1e1e1e 以亮度表层级）', TP, 'THEME_PRESETS[dark]', "colors: { accent: '#ecebe8', chart: DEFAULT_THEME.chart, bg: '#121212', text: '#ecebe8', muted: '#a3a19f' },", 'dark'),
        ('color.border.high-contrast-alpha', 0.28, 'ratio', '系统高对比度模式下强制提升的边框不透明度（强边框 0.48）', S, 'html.native-high-contrast --line-alpha', '--line-alpha: 0.28 !important;', 'all'),
        ('font.family.widget-ui', 'ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace', 'font-stack', '小组件、Edge Dock 与 Notch 默认等宽界面字体栈', FS, 'DEFAULT_INTERFACE_FONT', "const DEFAULT_INTERFACE_FONT = 'ui-monospace, SFMono-Regular, Menlo, Consolas, \"Liberation Mono\", monospace';", 'all'),
        ('font.family.dashboard-ui', '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif', 'font-stack', '独立宽屏 Dashboard 默认无衬线界面字体栈', FS, 'DEFAULT_DASHBOARD_INTERFACE_FONT', "const DEFAULT_DASHBOARD_INTERFACE_FONT = '-apple-system, BlinkMacSystemFont, \"Segoe UI\", Roboto, sans-serif';", 'all'),
        ('font.family.display', '-apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", sans-serif', 'font-stack', '总用量大数字、实时速率与卡片标题专用显示字体栈', FS, 'DEFAULT_DISPLAY_FONT', "const DEFAULT_DISPLAY_FONT = '-apple-system, BlinkMacSystemFont, \"SF Pro Display\", \"Segoe UI\", sans-serif';", 'all'),
        ('font.scale.presets', 'standard: 1 / larger: 1.1 / largest: 1.2', 'scale-map', '全局三档字号缩放系数（驱动 --ui-text-scale）', FS, 'TEXT_SIZE_SCALES', 'const TEXT_SIZE_SCALES = Object.freeze({ standard: 1, larger: 1.1, largest: 1.2 });', 'all'),
        ('font.size.body-base', 0.6875, 'rem', '小组件正文基准字号（标准缩放下为 11px）', S, 'body font-size', 'body { font-size: 0.6875rem; }', 'all'),
        ('font.size.total-figure', 'clamp(30px, 11vw, 46px)', 'css-length', '主面板总 Token 核心读数响应字号（配合 tabular-nums）', S, '.total-number font-size', 'font-size: clamp(30px, 11vw, 46px);', 'all'),
        ('radius.shell.default', 14, 'px', '主小组件壳与 Dashboard 卡片标准圆角（macOS 旧版 10px）', S, '.shell clip-path', 'clip-path: inset(0 round 14px);', 'all'),
        ('radius.shell.windows', 8, 'px', 'Windows 11 原生窗口圆角规范（方形玻璃模式回退 0px）', S, 'html.is-windows --windows-widget-radius', '--windows-widget-radius: 8px;', 'all'),
        ('radius.floating-bubble', 17, 'px', '悬浮气泡收缩拉手胶囊圆角', S, ':root --floating-bubble-radius', '--floating-bubble-radius: 17px;', 'all'),
        ('elevation.shell.shadow', '0 22px 55px rgba(0, 0, 0, 0.36)', 'box-shadow', '主小组件悬浮壳外阴影（原生 Liquid Glass 激活时置 none）', S, '.shell box-shadow', 'box-shadow: 0 22px 55px var(--shadow);', 'all'),
        ('elevation.liquid-glass.specular', 'inset 0 1px 0 rgba(255, 255, 255, 0.16), inset 0 -1px 0 rgba(255, 255, 255, 0.035)', 'box-shadow', 'macOS Liquid Glass 胶囊与浮层上下折射内高光边', S, '--liquid-glass-specular', '--liquid-glass-specular: inset 0 1px 0 rgba(255, 255, 255, 0.16), inset 0 -1px 0 rgba(255, 255, 255, 0.035);', 'all'),
        ('layout.window.widget-default', '340 x 650', 'px', '主桌面悬浮小组件默认窗口宽高（下限 240x140）', MAIN, 'DEFAULT_WINDOW', 'const DEFAULT_WINDOW = { width: 340, height: 650 };', 'all'),
        ('layout.dashboard.content-max-width', 1380, 'px', '独立宽屏 Dashboard 主内容最大宽度（默认窗 1180x760，槽距 22px / 卡片间距 14px）', DC, '--dash-content-width', '--dash-content-width: 1380px;', 'all'),
        ('layout.edge-dock.rail-width', 64, 'px', 'Edge Dock 停靠轨道标准逻辑宽（凹肩 28px，气泡详情卡 280px）', EDG, 'EDGE_DOCK_METRICS.railWidth', 'railWidth: 64,', 'all'),
        ('layout.notch.open-dimensions', '640 x 240', 'pt', 'macOS 灵动刘海展开面板基准尺寸（圆角 40.5pt，凹弧 18pt）', NG, 'NOTCH_METRICS.openWidth', 'openWidth: 640,', 'all'),
        ('motion.segment.indicator', '220ms cubic-bezier(0.32, 1.18, 0.48, 1)', 'css-transition', '全端分段控制器与周期 Tab 滑动胶囊微过冲动效', S, '--segment-motion', '--segment-motion: 220ms cubic-bezier(0.32, 1.18, 0.48, 1);', 'all'),
        ('motion.spring.card-move', 'response: 0.5s, damping: 0.86, max: 650ms', 'spring', 'Edge Dock 与配额历史卡跨窗定位解析欠阻尼弹簧参数', CS, 'CARD_SPRING', 'const CARD_SPRING = Object.freeze({ response: 0.5, damping: 0.86 });', 'all'),
    ]
    for name, val, unit, usage, path, sym, needle, theme in token_rows:
        token(p, name, val, unit, usage, ref(path, sym, needle), theme)

    # Design-language, architecture & interaction docs
    doc(
        p,
        'design-language/overview.md',
        'Token Monitor 桌面端（v0.114.0）是一套面向开发者常驻桌面的 **“精密仪表盘 + 光学玻璃（Optical Glass）”** 跨平台设计语言。全端 100% 零前端框架纯手工 HTML/CSS/JS 渲染，在主悬浮小组件（`340×650`）、宽屏 Dashboard（`1180×760`）、贴边凹弧 Edge Dock（`64px` 轨 + `280px` 气泡卡）、macOS 灵动刘海 Notch（`640×240`）与悬浮气泡（`18×34`）间共享同一套 CSS 变量与语义规则。\n\n'
        '## 核心特征\n\n'
        '- **去色相中性玻璃与语义解耦**：Light（`#ffffff`）与 Dark（`#121212`）预设刻意去色相，防止 macOS Liquid Glass 放大暖色调偏色；状态语义色（`--success`/`--blue`/`--orange`/`--yellow`/`--red`）独立于用户可自定义强调色与图表主色。\n'
        '- **精密字体分工与零抖动读数**：小组件默认 `ui-monospace`、Dashboard 默认无衬线、核心数字使用 Display 字体栈；Windows 简繁汉字通过 `unicode-range` 单独映射不污染西文/数字；全渲染器共 127 处显式 `font-variant-numeric: tabular-nums`。\n'
        '- **全局禁用原生 Tooltip 与非激活聚焦**：所有 Electron 表面禁止原生 `title` 属性以防窗体隐藏后残影，统一采用应用内浮层与 ARIA；Edge Dock 与 Notch 均采用非激活置顶窗口不抢夺 IDE 焦点。\n'
        '- **三态减动治理**：`motionPreference.js` 提供 `system` / `on` / `off` 三态 `reduceMotion`，在 CSS 双选择器守卫与 JS 动画控制器中全面落地。\n\n'
        '## 分析与子项目边界\n\n'
        '分析：该设计语言最值得迁移的是“单源几何引擎 + 纯 Web 标准 API（WAAPI / Popover / Anchor Positioning / SVG Filter）+ 严格性能预算护栏”。仓内 `site/`（含 React Bits Commons Clause 光效图）、`native/macos/`（SwiftUI WidgetKit）、`src/agent/tui/`（Ink）与 `worker/` 属独立子工程，不混入主桌面 Token。',
        [
            ref('package.json', 'version', '"version": "0.114.0"'),
            ref(S, ':root --glass-rgb', '--glass-rgb: 48, 52, 56;'),
            ref(TP, 'THEME_PRESETS[light]', "colors: { accent: '#1f1e1c', chart: DEFAULT_THEME.chart, bg: '#ffffff', text: '#1f1e1c', muted: '#54524e' },"),
            ref(MP, 'motionPreference VALUES', "const VALUES = new Set(['system', 'on', 'off']);"),
            ref(FS, 'DEFAULT_INTERFACE_FONT', "const DEFAULT_INTERFACE_FONT = 'ui-monospace, SFMono-Regular, Menlo, Consolas, \"Liberation Mono\", monospace';"),
        ],
    )
    doc(
        p,
        'design-language/colors.md',
        'Token Monitor 采用 **5 槽可定制接口色 + 自动亮度翻转表面 + 独立状态语义层** 的三层色彩体系（`TM1`/`TM2` 主题分享码可无损编解码）。\n\n'
        '## 主题预设与表面自适应\n\n'
        '- **Classic 默认（`:root`）**：`bg: #303438`（`--glass-rgb: 48, 52, 56`、`--glass-alpha: 0.68`）、`text: #eef5fb`、`muted: #a3adbb`、`accent: #b7ead4`、`chart: #73bdf5`；次级可读文本由 `--readable-muted: color-mix(in srgb, var(--muted) 78%, var(--text))` 提升对比度。\n'
        '- **Light 预设**：`bg: #ffffff`、`text/accent: #1f1e1c`、`muted: #54524e`，去色相防止 Liquid Glass 偏黄；浅底依据 Rec.601 感知亮度 `(0.299r + 0.587g + 0.114b)/255 > 0.6` 自动翻转 `--overlay-rgb`/`--line-rgb`/`--panel-rgb`，并切换语义成功色为高对比深绿 `#18794e`。\n'
        '- **Dark 预设**：`bg: #121212`、`text/accent: #ecebe8`、`muted: #a3a19f`，卡片表面 `--panel-rgb: 30, 30, 30` 以亮度抬升替代重阴影。\n\n'
        '## 语义色、热力阶与高对比降级\n\n'
        '- `--success`（深 `#b7ead4` / 浅 `#18794e`）、`--blue`（`rgb(115, 189, 245)`）、`--orange`（`#f4a073`）、`--purple`（`#b394f4`）、`--yellow`（`#f1d973`）、`--red`（`#f47788`）。\n'
        '- 热力图 4 级色阶 `--chart-heat-{1..4}-rgb` 在自定义图表色时按 `tint = (level - 1) * 0.18` 向白色线性插值生成。\n'
        '- 系统高对比度（`html.native-high-contrast`）强制 `--line-alpha: 0.28` / `--line-strong-alpha: 0.48`；降透明（`native-reduced-transparency` / `native-material-opaque`）撤除全部 `backdrop-filter` 回退纯色。\n'
        '- 70+ 第三方 AI 厂商配色位于 `vendorPresentation.js`（带暗面抬升 `widgetColor` 与 `widgetInk`，默认回退 `#6ab4f0`），仅作语义映射参考，商标归原权利人所有。',
        [
            ref(S, ':root --readable-muted', '--readable-muted: color-mix(in srgb, var(--muted) 78%, var(--text));'),
            ref(TP, 'LIGHT_SUCCESS', "const LIGHT_SUCCESS = '#18794e';"),
            ref(TP, 'THEME_PRESETS[dark]', "colors: { accent: '#ecebe8', chart: DEFAULT_THEME.chart, bg: '#121212', text: '#ecebe8', muted: '#a3a19f' },"),
            ref(S, 'html.native-high-contrast --line-alpha', '--line-alpha: 0.28 !important;'),
            ref('src/shared/vendorPresentation.js', 'DEFAULT_VENDOR_COLOR', "const DEFAULT_VENDOR_COLOR = '#6ab4f0';"),
        ],
    )
    doc(
        p,
        'design-language/typography.md',
        '## 三层字体栈与 Windows CJK 区间隔离\n\n'
        '- **小组件/Edge Dock/Notch 界面字**：`ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace`，保证高密度数据对齐。\n'
        '- **Dashboard 界面字**：`-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`。\n'
        '- **显示字（核心读数与卡片标题）**：`-apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", sans-serif`。\n'
        '- **汉字 `unicode-range` 隔离**：`styles.css` 定义 7 组纯 `local(...)` `@font-face`（Noto Sans SC/HK/TC、YaHei UI、JhengHei UI），限定 `U+3400-4DBF, U+4E00-9FFF, U+F900-FAFF, U+20000-2FFFF, U+30000-323AF`，使 Windows 中文显示清晰且绝不破坏拉丁字母与数字的等宽节奏。\n\n'
        '## 字号缩放与 `tabular-nums`\n\n'
        '- 根元素 `font-size: calc(16px * var(--ui-text-scale))` 响应三档预设：`standard: 1`、`larger: 1.1`、`largest: 1.2`。\n'
        '- 小组件基准正文 `0.6875rem`（11px），Tab/辅助标签 `9px`，核心总量 `.total-number` 为 `clamp(30px, 11vw, 46px)`（字重 500、行高 1.05）；Notch 主数字 `40px`，配额数值随 2/3/4 窗口梯度收缩（`30px → 24px → 20px`）。\n'
        '- 全渲染器 CSS 共 127 处显式 `font-variant-numeric: tabular-nums`，保障动态计数与数字滚轮零列宽抖动。',
        [
            ref(FS, 'DEFAULT_INTERFACE_FONT', "const DEFAULT_INTERFACE_FONT = 'ui-monospace, SFMono-Regular, Menlo, Consolas, \"Liberation Mono\", monospace';"),
            ref(FS, 'DEFAULT_DASHBOARD_INTERFACE_FONT', "const DEFAULT_DASHBOARD_INTERFACE_FONT = '-apple-system, BlinkMacSystemFont, \"Segoe UI\", Roboto, sans-serif';"),
            ref(FS, 'TEXT_SIZE_SCALES', 'const TEXT_SIZE_SCALES = Object.freeze({ standard: 1, larger: 1.1, largest: 1.2 });'),
            ref(S, 'body font-size', 'body { font-size: 0.6875rem; }'),
            ref(S, '.total-number font-size', 'font-size: clamp(30px, 11vw, 46px);'),
        ],
    )
    doc(
        p,
        'design-language/spacing.md',
        '## 跨平台圆角与 Liquid Glass 胶囊化\n\n'
        '- **主壳圆角**：macOS 新版/Linux `14px`（配 `clip-path: inset(0 round 14px)`），macOS 旧版 `10px`，Windows 11 `--windows-widget-radius: 8px`（禁 `clip-path` 避锯齿，方形玻璃回退 `0px`）；Onboarding 窗口 `20px`；悬浮气泡拉手 `17px`。\n'
        '- **专用表面圆角**：Dashboard 卡片 `14px`；Edge Dock 轨 `20px` / 详情气泡 `18px`；Notch 展开 `40.5pt` / 静默 `12pt`。\n'
        '- **Liquid Glass 胶囊覆写**：`html.native-liquid-glass` 下分段控件、Tab 与按钮自动切 `999px` 胶囊圆角，浮层圆角由 `7px` 升至 `14px`，并叠加上下双折射内高光 `--liquid-glass-specular`。\n\n'
        '## 间距标尺与阴影防坑\n\n'
        '- 小组件内边距 `12px 14px 14px`、`gap: 8px`；进度条高 `6px`（圆角 `3px`），上下文剩余微条 `3px`。\n'
        '- Dashboard 最大宽 `1380px`、槽距 `22px`、卡片间距 `14px`。\n'
        '- 主壳阴影 `0 22px 55px rgba(0, 0, 0, 0.36)` 在原生 Liquid Glass 激活时置 `none` 与透明底避免双重着色；主壳刻意不设 `backdrop-filter`，避免对透明窗口背后空像素浪费 GPU 模糊采样。',
        [
            ref(S, '.shell clip-path', 'clip-path: inset(0 round 14px);'),
            ref(S, 'html.is-windows --windows-widget-radius', '--windows-widget-radius: 8px;'),
            ref(S, '.shell box-shadow', 'box-shadow: 0 22px 55px var(--shadow);'),
            ref(S, '--liquid-glass-specular', '--liquid-glass-specular: inset 0 1px 0 rgba(255, 255, 255, 0.16), inset 0 -1px 0 rgba(255, 255, 255, 0.035);'),
            ref(DC, '--dash-content-width', '--dash-content-width: 1380px;'),
        ],
    )
    doc(
        p,
        'design-language/layout.md',
        '## 多形态窗口尺寸契约\n\n'
        '- **主悬浮小组件（Widget）**：默认 `340×650`（最小 `240×140`，最大 `1200×1400`）。\n'
        '- **宽屏仪表盘（Dashboard）**：默认 `1180×760`（最小 `720×520`），内容区最大 `1380px`，主视觉双栏 `minmax(0, 1.85fr) minmax(292px, 0.95fr)`。\n'
        '- **Onboarding 引导窗**：不可缩放 `680×520`，圆角 `20px`。\n'
        '- **悬浮气泡**：收缩拉手 `18×34`（下限 `12×32`），按窗口中心线自动吸附屏幕左右缘。\n'
        '- **Edge Dock**：逻辑宽 `64px`、凹肩 `28px`、普通格 `70px`（紧凑 `54px`）、气泡详情卡 `280px + 12px tail`，支持 `0.75–1.5` 缩放及超工作区二分压缩拟合。\n'
        '- **macOS Notch**：展开 `640×240pt`（高受 `min(480, usableHeight*0.382)` 约束），摄像头双耳等宽留 `4pt` 间隙，悬停微扩 `10×5pt`。\n\n'
        '## 响应式断点与高 DPI 防漂移\n\n'
        '- **Widget 极窄断点**：`<= 300px` 压缩排行卡片；`<= 270px` 隐藏 Recap 粒子画布；`<= 239px && height >= 134px` 周期 Tab 下移为 3 列网格并改用边框指示；`<= 239px && height < 134px` 隐标题保留 `12px` 无框抓手。\n'
        '- **Dashboard 断点**：`<= 960px` 双栏全堆叠单列；`<= 900px` / `<= 840px` 折叠订阅与次级列；`<= 800px` 顶栏 Tab 收紧至 `7px`。\n'
        '- **分数 DPI 防膨胀**：`windowState.js` 以 `BOUNDS_ROUNDING_DIP = 4` 防止 125%/150% 缩放下 `getBounds()` 舍入误差累积导致窗口越开越大。',
        [
            ref(MAIN, 'DEFAULT_WINDOW', 'const DEFAULT_WINDOW = { width: 340, height: 650 };'),
            ref(DC, '--dash-content-width', '--dash-content-width: 1380px;'),
            ref(EDG, 'EDGE_DOCK_METRICS.railWidth', 'railWidth: 64,'),
            ref(NG, 'NOTCH_METRICS.openWidth', 'openWidth: 640,'),
            ref('src/electron/windowState.js', 'BOUNDS_ROUNDING_DIP', 'const BOUNDS_ROUNDING_DIP = 4;'),
        ],
    )
    doc(
        p,
        'architecture/overview.md',
        '## 进程隔离与渲染器组织\n\n'
        '- **渲染器共享与内存纪律**：桌面窗口通过 Chromium `process-per-site` 共享渲染器，启用 `--max-semi-space-size=8 --expose-gc` 控制堆内存；采集、归档与网络请求隔离于 `usageWorker.js` 独立进程。\n'
        '- **无重载气泡迁移**：Windows 悬浮气泡折叠/展开通过把同一 `WebContentsView` 在 `BaseWindow` 宿主间迁移完成，迁移前快照焦点与滚动位置（含 `0` 值）并在绘制前恢复。\n'
        '- **单向不可变快照发布**：`statsPublisher.js` + `statsDelivery.mts` 使用统一快照 ID 向各窗口按需推送投影（隐藏窗跳过全量渲染），Live Rate 走独立高频通道。\n'
        '- **双端纯函数与跨平台材质桥**：`themePresets.js`、`fontSettings.js`、`motionPreference.js`、`edgeDock/shapes.js` 均采用 UMD/IIFE 双端暴露，既服务 Electron 主进程与浏览器渲染，也可脱离 Electron 直接跑 `node:test`；原生玻璃与非激活点击分别通过 macOS `koffi`/AppKit 与 Windows `DockBackdrop.exe`（Direct2D + WinRT `HostBackdropBrush`）实现。\n'
        '- **安全边界**：渲染器默认拒绝访问原始凭证；内置插件运行在独立无 Node 集成渲染视图与单一按需宿主进程中。',
        [
            ref(DOC_ARCH, 'desktop architecture overview', 'process-per-site'),
            ref(EDS, 'railCommands', "function railCommands({ width, height, side = 'right', shoulder, radius, open = false, floating = false, floatingProgress = floating ? 1 : 0 }) {"),
            ref('src/electron/windowsBackdropMode.js', 'Win11 Mica threshold', "return Number(osRelease.split('.')[2]) >= 22621;"),
            ref('src/electron/onboardingWindow.mts', 'ONBOARDING_CORNER_RADIUS', 'const ONBOARDING_CORNER_RADIUS = 20;'),
        ],
    )
    doc(
        p,
        'interactions/overview.md',
        '## 三态减动与无障碍纪律\n\n'
        '- `motionPreference.js` 定义 `system` / `on` / `off` 三态 `reduceMotion`，CSS 侧统一以 `:root[data-reduce-motion="on"]` 与 `@media (prefers-reduced-motion: reduce) { :root:not([data-reduce-motion="off"]) ... }` 双守卫覆盖（`styles.css` 86 处、`dashboard.css` 17 处、`onboarding.css` 13 处）；JS 动效引擎均注入 `reducedMotion()` 回调直达终态。\n'
        '- 禁用 `button:focus` 默认轮廓的同时，为全部交互控件显式提供高对比 `:focus-visible` 焦点环（主控件 `2px` 强调色、Notch `2px var(--blue)`）。\n'
        '- 趋势图支持 `ArrowLeft/ArrowRight/Home/End` 键盘巡检与 `aria-live="polite"`；自定义选择器支持完整 ARIA combobox、方向键、PageUp/Down、Home/End 与 `700ms` 前缀键入检索。\n\n'
        '## 非激活悬浮、手势滤波与全局快捷键\n\n'
        '- Edge Dock 与 Notch 全程以非激活悬浮窗运行，点击交互直达渲染器而不抢夺当前 IDE/终端焦点；静默 Notch 穿透鼠标事件。\n'
        '- Notch 滚轮切页内置 Lethargy 惯性滤波（`250ms` 间隔、`24pt` 距离门槛、`4pt` 反转与 `0.5` 衰减），过滤触控板余震防止连续误翻页。\n'
        '- `windowShortcut.js` 以 `CommandOrControl`/`Alt` 跨平台存储快捷键，按系统格式化为 `Cmd/Option` 或 `Ctrl/Alt`，支持 `Escape` 取消、`Backspace/Delete` 清空。',
        [
            ref(MP, 'shouldReduceMotion', 'function shouldReduceMotion(value, systemReduced = false) {'),
            ref(NC, 'SCROLL_GESTURE_GAP_MS', 'const SCROLL_GESTURE_GAP_MS = 250;'),
            ref(SC, 'typeahead timeout', 'search = now - searchAt > 700 ? key : search + key;'),
            ref(S, '.select-control-trigger:focus-visible', '.select-control-trigger:focus-visible { outline: 2px solid rgba(var(--accent-rgb), 0.65); outline-offset: 2px; }'),
            ref('src/electron/windowShortcut.js', 'formatWindowToggleShortcut', 'function formatWindowToggleShortcut('),
        ],
    )

    # 6 high-value components
    component(
        p,
        'edge-dock-rail-and-card',
        '贴边凹弧停靠轨与弹出详情卡',
        [
            ref(EDG, 'EDGE_DOCK_METRICS.railWidth', 'railWidth: 64,'),
            ref(EDG, 'EDGE_DOCK_METRICS.shoulder', 'shoulder: 28,'),
            ref(EDG, 'EDGE_DOCK_METRICS.bubbleWidth', 'bubbleWidth: 280,'),
            ref(EDG, 'EDGE_DOCK_TIMING.revealDelayMs', 'revealDelayMs: 140,'),
            ref(EDG, 'EDGE_DOCK_TIMING.hideDelayMs', 'hideDelayMs: 320,'),
            ref(EDS, 'railCommands', "function railCommands({ width, height, side = 'right', shoulder, radius, open = false, floating = false, floatingProgress = floating ? 1 : 0 }) {"),
            ref(EDS, 'bubbleCommands', "function bubbleCommands({ width, height, side = 'right', tail, tailY, neck, radius }) {"),
            ref(EDC, 'RAIL_MORPH_MS', 'const RAIL_MORPH_MS = 160;'),
            ref(EDD, '.edge-dock-ring-fill', 'transition: stroke-dashoffset 420ms cubic-bezier(0.2, 0.8, 0.2, 1), filter 180ms ease;'),
        ],
        use='常驻屏幕左/右边缘的非激活监控停靠轨，默认缩为拉手或贴边常驻，悬停/点击提供商配额环或统计格时在内侧弹出带尖尾详情气泡卡，全程不抢夺当前 IDE/终端焦点。',
        structure='三窗口协同（peek 拉手窗 + rail 凹形停靠轨窗 + bubble 详情卡窗）。每窗由底层全窗 `<svg class="edge-dock-shape">`（同时输出同源贝塞尔指令给 macOS Vibrancy/Liquid Glass 遮罩或 Windows Direct2D HostBackdrop）与上层 `.edge-dock-content` 单元格/卡片内容组成。',
        parameters='轨道宽 64px、凹肩 28px、圆角 20px、格高 70px（紧凑 54px）/统计格 56px（紧凑 48px）；拉手 10×88px（靠近 48px 唤醒放大至 8×80px）；气泡卡宽 280px + 12px 尖尾（圆角 18px）；指针意图延时：展开 140ms（落拉手 <=60ms）、隐藏宽限 320ms、气泡 70ms、双屏越界容错 24px；缩放 0.75–1.5（预设 0.85/1/1.25）且超工作区二分压缩；离边 >24px 经 160ms 变形为悬浮胶囊。',
        states='hidden（拉手）、approach（靠近放大）、revealed（展开轨道）、focused-cell（环形发光 + 气泡卡）、dragging（拖边/浮空变形）、alwaysExceptFullScreen（全屏自动隐退）；单元格具 running（旋转内弧）、waiting（橙色脉动环优先于 running）、stale/error（35% 透明度）、low/critical 告警态。',
        api='输入：cells、settings（mode/side/size/bubbleSize/allDisplays）、appearance、limitProbes；输出：onPlacementChange、onRefreshLimits、onToggleRateMode、onSwitchCodexAccount、performHaptic；纯状态机 `createEdgeDockIntent().tick(input, now)` 返回 reveal/retract/bubble 副作用。',
        behavior='隐藏态通过 `.is-surface-hidden * { animation-play-state: paused !important; }` 冻结全部永久动画；macOS <=15 隐藏时停泊窗体到屏外规避空间切屏闪烁；Windows 详情卡弹簧移动期间保持全高并跳过交叉淡出防透明 HWND 卡顿。',
        migration='复用 `edgeDock/geometry.js` + `shapes.js` 纯几何与指针走廊意图状态机（140ms 驻留 / 320ms 宽限 / `edgeDockCorridorBounds` 防斜移误关），在 Web 中以单层浮动容器 + SVG 路径替代三窗口宿主。',
        example='const intent = createEdgeDockIntent();\nconst effects = intent.tick({ inTrigger: true, inRail: false, inBubble: false }, Date.now());\nconst d = toSvgPath(railCommands({ width: 64, height: 320, side: "right", shoulder: 28, radius: 20 }));',
        avoid='强依赖桌面级指针轮询与非激活置顶窗口，不适用于触屏移动设备、Linux 原生 Wayland（无全局坐标）或复杂模态输入表单。',
        related=[PID + '.animation.edge-dock-card-spring'],
    )

    component(
        p,
        'macos-notch-panel',
        '灵动刘海交互面板',
        [
            ref(NG, 'NOTCH_METRICS.openWidth', 'openWidth: 640,'),
            ref(NG, 'NOTCH_METRICS.openHeight', 'openHeight: 240,'),
            ref(NG, 'NOTCH_METRICS.openRadius', 'openRadius: 40.5,'),
            ref(NC, 'NOTCH_SPRINGS.open', 'open: { response: 0.45, damping: 0.62 },'),
            ref(NC, 'SCROLL_GESTURE_GAP_MS', 'const SCROLL_GESTURE_GAP_MS = 250;'),
            ref(NR, 'NOTCH_GLASS_PROFILE', 'const NOTCH_GLASS_PROFILE = Object.freeze({ cap: 0.24, fade: 0.50 });'),
            ref(NCSS, '.notch-body blur', 'opacity: var(--notch-content-opacity, 0); filter: blur(calc((1 - var(--notch-content-progress, 0)) * 10px)); }'),
            ref(NCSS, '--notch-spring', '--notch-spring: cubic-bezier(.3, 1.2, .4, 1);'),
        ],
        use='附着于 macOS 硬件刘海（或无刘海屏幕顶部居中胶囊）的单壳多页实时监控面板，静默态双耳展示活跃声波/配额摘要，展开后在同一轮廓内切换 Home（总览+7 日柱图）、Limits（三列横向分页限额）与 Sessions 三页。',
        structure='单非激活顶层窗，内含统一路径底廓 `<svg class="edge-dock-shape">`（Liquid Glass 附着态含摄像头黑色渐变遮罩与 `0.75px` 玻璃镶边）、顶部三栏 `.notch-summary`（左耳/摄像头间隙/右耳）与展开主体 `.notch-body > .notch-panel`（`34px` 顶栏 + `176px` 三页区）。',
        parameters='展开 640×240pt（受 `min(480, usableHeight*0.382)` 约束）、展开圆角 40.5pt / 凹弧 18pt、静默圆角 12pt / 凹弧 8pt、摄像头安全距 4pt、悬停微探头 +10×5pt、过冲画布余量 12%、阴影模糊 19.5pt / 下移 6.5pt；连续曲率控制点 k=0.32（展开）/ 0.448（静默）；Limits 每页 3 列超页露 64px 渐隐预览；近顶轮询 16ms、离开隐藏 100ms、Lethargy 滚动惯性滤波 250ms / 24pt。',
        states='resting（鼠标穿透、显示双耳摘要或 5 柱声波、主体 `inert` 且停动画）→ peek（微探头）→ open（解除 `inert` 渐清晰展开）→ quietFullScreen / summaryDismissed；支持 black / vibrancy / liquid-glass / liquid-glass-clear 四外观。',
        api='输入 payload（geometry/expanded/summary/panel/cells/motion/style/appearance）；桥接 reportNotchSize、reportMotionFrame、setNativeWave、onAnimate、onMotion；内部维护数字平滑表与 Lethargy 滚动惯性态。',
        behavior='冷启动先透明静默测量再弹摘要防闪跳；单会话活跃时可选由原生活动层 `nativeWave` 接管声波实现零 Chromium 唤醒；静默数字用 `0–9` 竖条纯 `translateY` 滚动避免重光栅化。',
        migration='统一路径拓扑（`notchCommands`）、双耳等宽对齐算法、Lethargy 惯性滚轮切页状态机与 `blur((1-p)*10px)` 渐清晰展开均可在 Web 顶部控制岛或 PWA 通知胶囊中零依赖重建。',
        example='const cmds = notchCommands(640, 240, true, true, 32, 1);\nconst frame = springState(elapsedSec, NOTCH_SPRINGS.open, initialVelocity);',
        avoid='硬件刘海安全区探测、AppKit 局部横滑监听与原生遮罩属 macOS 专属；`< 640px` 窄屏需重排三列 Limits 内容。',
        related=[PID + '.animation.notch-spring-morph'],
    )

    component(
        p,
        'accessible-searchable-select',
        '原生代理可搜索无障碍下拉选择器',
        [
            ref(SC, 'popupPosition', "function popupPosition(rect, viewport, { width = rect.width, height = 320, align = 'start', heightLimit = 320, preferAbove = false } = {}) {"),
            ref(SC, 'hasSearch', "function hasSearch() { return searchable === true || searchable === 'auto' && options.length >= 12; }"),
            ref(SC, 'typeahead timeout', 'search = now - searchAt > 700 ? key : search + key;'),
            ref(S, '.select-control-trigger:focus-visible', '.select-control-trigger:focus-visible { outline: 2px solid rgba(var(--accent-rgb), 0.65); outline-offset: 2px; }'),
            ref(S, '.select-control-popup surface', 'rgba(var(--glass-rgb), var(--popup-surface-alpha, 0.76));'),
        ],
        use='替换样式割裂的原生 `<select>`，同时严格保留原生 `<select>` 作为表单值、禁用态与 `input`/`change` 事件唯一真相源；支持图标、字体预览、描述、分组与长列表自动搜索。',
        structure='隐藏原生 `<select hidden>` + 触发按钮 `<button role="combobox" class="select-control-trigger">` + 顶层 `<div class="select-control-popup" popover="manual">`（自动阈值以上含 `<input type="search" role="combobox">` + `<div role="listbox">` + 空态 `<div role="status">`）。',
        parameters='定位边距 gutter=8px、触发间隙 gap=4px、默认最大高 320px、空间不足自动向上翻转（`data-side="top|bottom"`）；含描述/搜索框最小宽 220px、初始上限 360px 且不越视口；`searchable="auto"` 在 `options.length >= 12` 时启用搜索；键入前置检索超时 700ms；焦点环 `2px solid rgba(var(--accent-rgb), 0.65)` 偏移 2px。',
        states='closed、open-below / open-above、hover（非触屏指针高亮）、keyboard-highlight、disabled（opacity 0.5）、invalid（`aria-invalid="true"` 橙框 `--orange`）、filtered-empty。',
        api='`enhance(select, { getOptionMeta, getValueLabel, minPopupWidth, maxPopupHeight, align, searchable, searchLabel, emptyLabel })` 返回 `{ sync, open, close, destroy }`；外层滚动/缩放/可见性变化单帧 rAF 重定位或安全关闭。',
        behavior='文档级 `WeakMap` 互斥仅保留一个打开弹层；选中后同步写回原生 `select.value` 并派发冒泡 `input` 与 `change`；销毁时完整还原原始 `<select>` 属性与事件。',
        migration='零依赖纯标准 DOM 实现，可直接迁入任意 Web/Electron/Tauri 应用；若需兼容无 Popover API 环境，仅需把 `showPopover/hidePopover` 替换为 Portal + `z-index`。',
        example='const ctrl = TokenMonitorSelectControl.enhance(selectEl, {\n  searchable: "auto", maxPopupHeight: 320, align: "start",\n  getOptionMeta: (opt) => ({ description: opt.dataset.desc })\n});',
        avoid='显式拒绝 `<select multiple>` 或 `size > 1` 的多选列表框；依赖支持原生 Popover API 的现代内核。',
    )

    component(
        p,
        'live-token-rate-card',
        '实时 Token 速率波形卡片',
        [
            ref(LR, 'MIN_SPAN_MS', 'const MIN_SPAN_MS = 60_000;'),
            ref(LR, 'TRANSITION_MS', 'const TRANSITION_MS = 500;'),
            ref(S, '.live-token-rate anchor', 'anchor-name: --footer-live-rate;'),
            ref(S, '.live-token-rate-card', '.live-token-rate-card {'),
            ref(S, '.live-token-rate-card position-area', 'position-area: top center;'),
            ref(S, '.live-token-rate.is-fresh', 'animation: live-token-rate-flash 620ms cubic-bezier(0.22, 1, 0.36, 1);'),
        ],
        use='通过主小组件页脚实时速率按钮（或 Edge Dock 统计格）呼出，集中展示实时输出速率（`tok/s`）与燃速（`TPM`）、最近 1–5 分钟平滑折线波形与分设备/分模型明细。',
        structure='触发端 `.live-token-rate`（`anchor-name: --footer-live-rate` + 闪电图标 + 读数）+ 锚定于正上方的 `.live-token-rate-card`（`position-area: top center`），内部含标题状态点、左侧可切模式主数字 `.live-rate-figure`、右侧 `42%` 宽 `52px` 高 SVG 波形 `.live-rate-chart` 与底部可滚动模型明细列表。',
        parameters='卡片宽 `calc(280px + 2px)`（窄窗 `max-width: calc(100vw - 24px)`）、内边距 `12px 14px 10px`、锚距 `5px`、`:popover-open::before` 向下 6px 透明悬停桥接热区；主字号 `tok/s` 30px / `TPM` 24px；时间窗下限 `60_000ms`、SVG 坐标 `144×59`（渲染高 `52px`）、线宽 `1.5px`、路径插值 `500ms`、点脉冲 `480ms`、空闲淡退 `450ms`。',
        states='noSample（`—`）、live（状态点 `--success` + 新采样触发点脉冲与 620ms 闪电柔光）、idle（按钮降透明度 0.52、图表 0.7、点 0.55）、speed vs burn 一键切换；页脚刷新或打开设置时经 CSS `:has()` 自动避让隐藏。',
        api='`describe({ t, locale, compactUnits, sample, mode })` 输出纯视图模型；`render(card, { t, details, history, now, resolve, animate, opening })` 驱动渲染与 `WeakMap<SVGSVGElement, Plot>` 连续曲线状态。',
        behavior='速率低于 0.1 显示 `<0.1` 避免误报零值；空闲立即撤消活跃点脉冲；通过 `:popover-open::before` 透明桥接消除鼠标从触发按钮移入卡片时的悬停中断。',
        migration='纯函数 `describe`、单调保形 SVG 路径生成与 Anchor 悬停桥接完全独立于 Electron，可直接用于任意 AI 流式控制台或 APM 实时速率卡片。',
        example='const details = TokenMonitorLiveRateCard.describe({ t, locale: "zh-CN", sample, mode: "speed" });\nTokenMonitorLiveRateCard.render(cardEl, { t, details, history, animate: !reducedMotion });',
        avoid='依赖 CSS Anchor Positioning 与 Popover API；超过 20Hz 的超密采样需先降采样，否则 500ms 路径插值会持续重目标。',
        related=[PID + '.animation.live-rate-sparkline-morph'],
    )

    component(
        p,
        'top-layer-overlay-scrollbar',
        '跨顶层叠层悬浮滚动条',
        [
            ref(OSB, 'TRACK_WIDTH', 'const TRACK_WIDTH = 10;'),
            ref(OSB, 'TRACK_INSET', 'const TRACK_INSET = 1;'),
            ref(OSB, 'END_GAP', 'const END_GAP = 3;'),
            ref(OSB, 'MIN_THUMB', 'const MIN_THUMB = 20;'),
            ref(OSB, 'HIDE_DELAY', 'const HIDE_DELAY = 800;'),
            ref(S, '.tm-overlay-scrollbar-layer.is-visible', '.tm-overlay-scrollbar-layer.is-visible .tm-overlay-scrollbar-track { opacity: 1; }'),
            ref(S, '.tm-overlay-scrollbar-thumb transition', 'transition: width 120ms ease, height 120ms ease, background-color 120ms ease;'),
            ref(S, '.tm-overlay-scrollbar-thumb hover width', '.tm-overlay-scrollbar-track[data-axis="y"]:is(.is-hovered, .is-dragging) > .tm-overlay-scrollbar-thumb { width: 65%; }'),
        ],
        use='在窄桌面窗与 Top-Layer `popover`/`dialog` 环境中替代挤占宽度的原生滚动条，提供不占布局空间、自动隐退、悬停加粗与指针捕获拖拽的 macOS 风格叠层悬浮滚动条。',
        structure='宿主容器加 `.tm-overlay-scroll`（`scrollbar-width: none`），按容器是否处于 Top-Layer 动态在匹配宿主（或独立 `popover="manual"` 层）挂载 `.tm-overlay-scrollbar-layer` > `.tm-overlay-scrollbar-track[data-axis="y|x"]` > `.tm-overlay-scrollbar-thumb`。',
        parameters='轨宽 `TRACK_WIDTH = 10px`、内缩 `TRACK_INSET = 1px`、端隙 `END_GAP = 3px`、最短滑块 `MIN_THUMB = 20px`、静止淡隐延时 `HIDE_DELAY = 800ms`；轨道淡入淡出 `160ms ease`；滑块静默占轨宽 40%（alpha 0.28），悬停/拖拽 120ms 扩至 65%（alpha 0.52）；支持双轴交错避让与 RTL 修正。',
        states='hidden（`opacity: 0`）、visible（滚动/悬停显现）、hovered（加粗提亮并暂停隐藏计时）、dragging（`setPointerCapture` 按比例拖动）、forced-colors（增加 `1px solid CanvasText` 边框）。',
        api='`mount(win, surfaceKey)` 按表面预设批量接管，支持 `<script data-surfaces="...">` 自动挂载；纯几何函数 `thumbGeometry()` 与 `dragPosition()` 可独立单测；自动换算 `zoom`/`transform` 浮层坐标。',
        behavior='监测祖先可见性与 `:popover-open` 状态并在退场后回收图层；使用 `AbortController` 与 `ResizeObserver` 统一解绑防内存泄漏；减弱动效关闭过渡。',
        migration='100% 标准 DOM API，可直接封装为桌面 Web/Electron/Tauri 通用滚动条指令，尤其适合大量使用 `<dialog>` 与 `popover` 的透明界面。',
        example='TokenMonitorOverlayScrollbar.mount(window, "dashboard");',
        avoid='不适合要求常驻固定导轨的传统数据网格或无需指针拖拽的纯移动端页面。',
    )

    component(
        p,
        'scoped-svg-content-blur',
        '顶层浮层局部 SVG 高斯模糊遮罩',
        [
            ref(CB, 'feGaussianBlur stdDeviation=6', "const blur = node('feGaussianBlur', { in: 'SourceGraphic', stdDeviation: 6, result: 'blurred', x, y, width: right - x, height: bottom - y });"),
            ref(CB, 'feComposite arithmetic', "node('feComposite', { in: 'outside', in2: 'inside', operator: 'arithmetic', k2: 1, k3: 1 }));"),
            ref(CB, 'beforetoggle listener', "document.addEventListener('beforetoggle', toggle, true);"),
        ],
        use='在启用原生透明玻璃的 Electron 桌面窗中，按活跃 Top-Layer 浮层（下拉菜单、抽屉、帮助气泡等）矩形并集动态生成 SVG 滤镜，仅对被浮层遮挡的下层页面源区域施加精确局部高斯模糊，解决嵌套 Top-Layer 无法独立 `backdrop-filter` 与整窗模糊耗尽 GPU 的痛点。',
        structure='在 `document.body` 注入不可见 `<svg class="content-blur-definitions" aria-hidden="true">`，为每个被遮挡源节点维护唯一 `<filter id="content-blur-N">`（管线：`feGaussianBlur` → 按浮层 `opacity` 设 `flood-opacity` 的 `feFlood` + `feMerge` → 互补 `feComposite(out/in)` → `feComposite(arithmetic, k2:1, k3:1)`），写入 `--content-blur-filter`。',
        parameters='高斯标准差 `stdDeviation = 6`（`sRGB`）、边缘防黑晕外扩 `18px`（`3 × stdDeviation`）、局部坐标 `0.01px` 精度缓存防重复建 DOM；监听 17 类顶层浮层选择器。',
        states='idle（无活跃浮层时彻底断开 Observer 并卸载 `<filter>` 零空闲开销）、active（捕获阶段 `beforetoggle` 入栈，退场由 `:popover-open`/`:modal` 完整包裹退出过渡）、disabled（页面隐藏、`native-reduced-transparency` 或 `native-material-opaque` 时停用释放）。',
        api='`TokenMonitorContentBlur.create({ document, window, root })` 返回 `{ dispose }` 并自动绑定 `pagehide` 清理。',
        behavior='`isAnimating()` 仅追踪有限时长（`endTime !== Infinity`）WAAPI 动画，刻意忽略无限旋转 Loading 图标防止静止菜单期间空转 rAF 耗电。',
        migration='标准 SVG 滤镜 + DOM API，可直接迁入任意使用 Top-Layer `<dialog>`/`popover` 的现代 Web 应用，实现“嵌套弹窗逐层模糊下层且自身保持锐利”。',
        example='const blurCtrl = TokenMonitorContentBlur.create({ document, window, root: document.getElementById("dashShell") });',
        avoid='仅模糊页面内 DOM 内容，不能替代 OS 原生材质模糊窗口背后其他桌面应用；透明降级模式必须主动关闭。',
    )

    # 7 high-value animations
    animation(
        p,
        'numeric-glyph-roll',
        '四通道二阶物理数字滚轮动效',
        'keyframe',
        [
            ref(TNA, 'glyphDuration', 'const glyphDuration = 650;'),
            ref(TNA, 'layoutDuration', 'const layoutDuration = 250;'),
            ref(TNA, 'easing', "const easing = 'cubic-bezier(0, 0, 0.58, 1)';"),
            ref(TNA, 'wave', 'const wave = 150;'),
            ref(TNA, 'periodPace', 'const periodPace = 32;'),
            ref(TNA, 'periodWave', 'const periodWave = 250;'),
            ref(TNA, 'retargetLayers', 'const retargetLayers = 2;'),
            ref(TNA, 'retargetFloor', 'const retargetFloor = 0.25;'),
            ref(TNA, 'position response', 'const position = index === 48 ? 1 : response(seconds, 0.55, 0.353);'),
            ref(TNA, 'travel ink ratio', 'const travel = matching ? 0 : direction * 0.59375 * ink;'),
            ref(RNM, 'rowNumberMotion.animate', 'function animate(el, from, to, duration = 420, capturedRoll = null, { synchronized = false, rollBatch = null } = {}) {'),
        ],
        effect='复刻 iOS 26.5 SwiftUI `.contentTransition(.numericText)` 质感：未变前后缀平滑位移，变动数位按增减方向自左向右空间波浪滚入/滚出，叠加 4 条闭式二阶阻尼响应（位移过冲、缩放、透明度与墨迹自适应高斯模糊）；另提供 420ms 四次缓出计数模式。',
        trigger='Token 总量、费用、Edge Dock/Notch 读数或明细行数值变化，及周期切换（`period: true` / `whole: true`）。',
        start={'translate_y_em': '±0.59375 * ink', 'scale': 0.3984375, 'opacity': 0, 'blur_em': '0.16 * ink'},
        end={'translate_y_em': 0, 'scale': 1, 'opacity': 1, 'blur_em': 0, 'restored_plain_text': True},
        timing=dict(
            duration_ms=dict(glyph=650, layout=250, live_wave=150, period_wave_cap=250, total_budget=900, row_count_default=420),
            delay_ms=dict(per_glyph='spatial wave 0..150ms (live) or min(250, 32*dx/fontSize)ms (period); 0ms on interrupted/whole'),
            easing=dict(sampled_glyph='linear', companion_layout='cubic-bezier(0, 0, 0.58, 1)', count_mode='1 - (1 - t)^4'),
            spring=dict(position_damping=0.55, position_period_s=0.353, body_damping=1, body_period_s=0.278, blur_damping=0.91, blur_period_s=0.398, smear_damping=1, smear_period_s=0.22),
            repeat=None,
        ),
        properties=dict(
            travel_ink_ratio=0.59375,
            min_scale=0.3984375,
            scale_span=0.6015625,
            blur_em_ink_ratio=0.16,
            piecewise_error_tolerance=0.002,
            base_samples=49,
            period_pace_ms_per_em=32,
            retarget_layers=2,
            retarget_floor=0.25,
            canvas_ink_ratio_fallback=0.72,
        ),
        sequence=[
            '48 段区间采样 4 条闭式二阶阻尼阶跃响应，二分抽稀至误差 <= 0.002 并缓存常规帧',
            'beginRolls() 两阶段批量读写 DOMRect 防布局抖动，统一对齐 document.timeline.currentTime',
            '固定宽实时读数（beginDigitRoll）移除 filter 仅动 transform/opacity 走纯合成层',
        ],
        mechanism='利用 WAAPI 播放抽稀后的物理关键帧包络，通过负边距 `mask-image` 在不改变行盒高度的前提下柔化裁切进出字形；完整读数保留在视觉隐藏的 `.token-number-reading` 供读屏读取，动态字形层标 `aria-hidden="true"`。分析上，四通道独立阻尼周期让位移动画略带弹性回弹的同时，模糊与主体缩放按临界/高阻尼收敛避免晃眼。',
        interrupt='`capture(el)` 读取在途字形当前计算态；周期连切每位最多保留 `retargetLayers = 2` 个退场层并舍弃透明度 `< 0.25` 残影，每个旧字形保留独立 `departedAt` 与 `exitDirection` 续跑。',
        accessibility='接入 `reducedMotion()` 直接调用 `settle()` 瞬切终值；读屏始终读取完整 `.token-number-reading` 而非零散单字。',
        performance='批量读写与关键帧缓存大幅降低 CPU 开销；但主大数字的 `filter: blur(...)` 会分配临时光栅表面，低端 GPU 上高频连续跳动须实机核验（实时高频读数已通过 `beginDigitRoll` 剔除 blur）。',
        use='高显著度 KPI 总量、费用、配额与大字实时读数。',
        avoid='未经视口预算裁切的数百行密集表格同时高频刷新。',
    )

    animation(
        p,
        'notch-spring-morph',
        '刘海四态解析弹簧展开与焦散渐显',
        'spring',
        [
            ref(NC, 'NOTCH_SPRINGS.open', 'open: { response: 0.45, damping: 0.62 },'),
            ref(NC, 'NOTCH_SPRINGS.close', 'close: { response: 0.42, damping: 1 },'),
            ref(NC, 'NOTCH_SPRINGS.peek', 'peek: { response: 0.32, damping: 0.68 },'),
            ref(NC, 'NOTCH_SPRINGS.unpeek', 'unpeek: { response: 0.3, damping: 1 }'),
            ref(NG, 'NOTCH_METRICS.overshoot', 'overshoot: 0.12,'),
            ref(NR, 'content opacity curve', "root.style.setProperty('--notch-content-opacity', Math.max(0, Math.min(1, frame.progress * 1.4 - 0.2)));"),
            ref(NCSS, '.notch-body blur', 'opacity: var(--notch-content-opacity, 0); filter: blur(calc((1 - var(--notch-content-progress, 0)) * 10px)); }'),
            ref(NCSS, 'notch-bar-rise', '.notch-panel.is-entering .notch-day-bar { animation: notch-bar-rise .7s var(--notch-spring) both; animation-delay: calc(.12s + var(--i, 0) * 40ms); }'),
        ],
        effect='macOS 刘海轮廓在静默、悬停微探头与展开面板间以闭式解析弹簧连续变形：展开带 0.62 欠阻尼微过冲（预留 12% 过冲画布），收起用临界阻尼 1.0 干脆落位；内容随同一弹簧进度从 10px 高斯模糊渐清晰浮现，7 日柱图按 40ms 错峰弹起。',
        trigger='指针移入刘海触发 peek / 悬停延时或点击滚轮展开 / 离开超过 100ms 或上滑收起。',
        start={'progress': 0, 'height_pt': 32, 'body_opacity': 0, 'body_blur_px': 10, 'body_inert': True},
        end={'progress': 1, 'width_pt': 640, 'height_pt': 240, 'body_opacity': 1, 'body_blur_px': 0, 'body_inert': False},
        timing=dict(
            duration_ms=None,
            delay_ms=dict(hover_open_configurable=[0, 100, 200, 300, 400, 500, 600], hide_grace=100, week_bar_base=120, week_bar_step=40),
            easing=dict(panel_spring_css='cubic-bezier(.3, 1.2, .4, 1)', panel_ease_css='cubic-bezier(.2, .8, .2, 1)'),
            spring=dict(open=dict(response=0.45, damping=0.62), close=dict(response=0.42, damping=1), peek=dict(response=0.32, damping=0.68), unpeek=dict(response=0.3, damping=1)),
            repeat=None,
        ),
        properties=dict(
            overshoot_share=0.12,
            content_blur_px=10,
            content_opacity_formula='clamp(0, 1, progress * 1.4 - 0.2)',
            hardware_shade_cap=0.24,
            hardware_shade_fade=0.5,
            shadow_blur_pt=19.5,
            shadow_drop_pt=6.5,
        ),
        sequence=[
            '渲染器 rAF 严格保持单帧在途，上报 reportMotionFrame(id, elapsed)',
            '主进程由 springState() 求解进度并同步插值 SVG 路径与原生玻璃遮罩',
            '更新 --notch-progress / --notch-content-opacity / blur((1-p)*10px)，展开后 7 日柱错峰 120+40i ms 弹起',
        ],
        mechanism='主进程闭式解析弹簧（持续时间按 1/120s 步长动态求误差 <0.001 稳定点，故 `duration_ms` 保持 `null`）配合渲染器单帧握手，避免原生遮罩队列堆积；全部动画值经 CSS 变量写入，杜绝每帧读取 `getComputedStyle` 回流。',
        interrupt='任意时刻反向触发直接携带当前瞬时 `velocity` 注入下一组弹簧（展开中途关闭无缝切入临界阻尼 `close`），取消旧 `motionId` rAF，移动期间挂起数据重绘直至落位。',
        gesture='双指垂直滚轮经 Lethargy 惯性滤波（250ms 间隔 / 24pt 距离）触发展开或收起摘要，另配 AppKit 局部横滑切页。',
        accessibility='`prefersReducedMotion()` 开启时跳过弹簧与原生声波直达终态；静默态 `.notch-body` 设 `inert` 与 `visibility: hidden`。',
        performance='单帧在途防背压、静默态停用 `drop-shadow`/`blur` 并暂停全部动画；展开瞬间驱动 `blur(10px)` 与原生玻璃重裁切开销较高，须在 macOS 实机验证帧率。',
        use='顶栏动态岛/胶囊展开面板与硬件贴合状态面板。',
        avoid='低配核显大面积频繁全屏变形或无顶部安全区的常规桌面窗口。',
    )

    animation(
        p,
        'edge-dock-card-spring',
        '贴边停靠详情卡跨窗解析弹簧与幽灵交叉淡入',
        'spring',
        [
            ref(CS, 'CARD_MOVE_MS', 'const CARD_MOVE_MS = 650;'),
            ref(CS, 'CARD_SPRING', 'const CARD_SPRING = Object.freeze({ response: 0.5, damping: 0.86 });'),
            ref(CM, 'CARD_FRAME_MS', 'const CARD_FRAME_MS = 16;'),
            ref(CM, 'CARD_FRAME_STALE_MS', 'const CARD_FRAME_STALE_MS = 64;'),
            ref(CW, 'CARD_FADE_IN_MS', 'const CARD_FADE_IN_MS = 150;'),
            ref(CW, 'CARD_FADE_OUT_MS', 'const CARD_FADE_OUT_MS = 120;'),
            ref(CSW, 'cardSwitch timing', "const timing = { duration: 160, easing: 'ease-in-out', fill: 'both' };"),
            ref(EDC, 'RAIL_UNFURL_MS', 'const RAIL_UNFURL_MS = 600;'),
            ref(EDD, '.edge-dock-root.is-revealing', '.edge-dock-root.is-revealing { animation: edge-dock-rail-in 150ms cubic-bezier(0.33, 1, 0.68, 1) both; }'),
            ref(EDD, '--edge-dock-unfurl-feather', '--edge-dock-unfurl-feather: 24px;'),
        ],
        effect='在 Edge Dock 不同单元格间切换焦点时，详情气泡卡与指心尖尾以欠阻尼解析弹簧（response 0.5s, damping 0.86, 上限 650ms）滑向新坐标与新高度，同时内部 DOM 通过幽灵克隆以 160ms 平滑交叉淡入淡出（文字不缩放变形），并与窗口淡入淡出（150/120ms）及轨道滑入（150ms）/羽化展开（600ms）协同。',
        trigger='指针在 Edge Dock 单元格间切换、首次弹出/收回详情卡、唤醒轨道或常驻模式冷启动展开。',
        start={'card_geometry': 'previous {x,y,width,height,tailY} + initialVelocity', 'incoming_opacity': 0, 'rail_shift_px': 14},
        end={'card_geometry': 'target bounds, velocity 0', 'incoming_opacity': 1, 'ghost_removed': True, 'rail_shift_px': 0},
        timing=dict(
            duration_ms=dict(move=650, crossfade=160, fade_in=150, fade_out=120, rail_in=150, rail_morph=160, rail_unfurl=600, card_enter=160, handle_retreat=110),
            delay_ms=dict(reveal_intent=140, hide_grace=320, first_bubble_intent=70),
            easing=dict(crossfade='ease-in-out', window_fade='1 - (1 - t)^3', rail_in='cubic-bezier(0.33, 1, 0.68, 1)', card_enter='ease-out', handle_retreat='ease-out'),
            spring=dict(response=0.5, damping=0.86),
            repeat=None,
        ),
        properties=dict(
            frame_interval_ms=16,
            windows_frame_stale_ms=64,
            rail_shift_px=14,
            card_enter_shift_px=3,
            unfurl_feather_px=24,
            unfurl_paint_wait_cap_ms=500,
        ),
        sequence=[
            '主进程 advanceCardFrame() 锁定进入该段时的 initialVelocity 求解多轴弹簧防递归失稳',
            'Windows 由渲染器 rAF 心跳驱动（超 64ms 未收帧退回 16ms 定时器），规避主进程定时器 31ms 抖动',
            'createCardSwitch() 克隆旧卡 DOM（去 id、标 inert 与 aria-hidden、保 scrollTop）以 160ms 交叉淡入淡出',
        ],
        mechanism='将跨窗口几何定位交给解析弹簧，将内容替换交给幽灵克隆淡入，避免高度变化挤压文字排版。Windows 端移动期保持窗口全高并跳过交叉淡出，换取透明 HWND 零卡顿。',
        interrupt='快速切换新单元格时把当前瞬时速度注入新弹簧实现连续转向；同卡中途收到数据重绘时继承 `incoming.currentTime` 不重播；跳至第三卡立即销毁旧幽灵防止叠影。',
        gesture='支持按住轨道拖拽调整垂直位置与跨边吸附（拖动期轮询提速至 16ms）。',
        accessibility='`reducedMotion()` 开启时窗口直达终态透明度、`cardSwitch` 返回 `null`、`dock.css` 停用根节点及全部子动画。',
        performance='Windows HostBackdrop 跟随约有 1 帧滞后换取零撕裂，实际视觉顺滑度需在 Windows 11 实机复核。',
        use='跨窗口/浮层位置连续跟随的侧栏详情卡、悬浮指标气泡或二级工具卡。',
        avoid='单文档内可直接用 CSS Transform 解决的普通局部弹窗。',
    )

    animation(
        p,
        'breakdown-flip-reorder',
        '高密度明细行 FLIP 重排、错峰入场与条形缩放',
        'layout',
        [
            ref(BRP, 'MAX_ANIMATED_BREAKDOWN_ROWS', 'const MAX_ANIMATED_BREAKDOWN_ROWS = 40;'),
            ref(BM, 'FLIP reorder animate', "], { duration: 280, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });"),
            ref(BM, 'enter stagger', 'const delay = synchronized ? 0 : Math.min(enteringIndex, 6) * 18;'),
            ref(BM, 'enter animate', "], { duration: 240, delay, easing: 'cubic-bezier(0.22, 1, 0.36, 1)', fill: 'backwards' });"),
            ref(RNM, 'rowNumberMotion default duration', 'function animate(el, from, to, duration = 420, capturedRoll = null, { synchronized = false, rollBatch = null } = {}) {'),
            ref(S, '.bar-fill', '.bar-fill {'),
        ],
        effect='用量排名或周期切换刷新列表时，保留行沿 Y 轴以 280ms FLIP 滑入新名次，新增行以 7px 上浮 + 18ms 错峰（上限 6 项）在 240ms 内淡入，占比条纯 GPU `scaleX` 与数字 420ms 同步推进；超 40 行自动熔断保护帧率。',
        trigger='快照更新引起排名/数值变化或切换周期（`synchronized: true`）。',
        start={'moved_translate_y_px': 'deltaY (|deltaY| > 0.5)', 'entering_opacity': 0, 'entering_translate_y_px': 7, 'bar_scale_x': 'previousScale or 0'},
        end={'moved_translate_y_px': 0, 'entering_opacity': 1, 'entering_translate_y_px': 0, 'bar_scale_x': 'var(--bar-scale)'},
        timing=dict(
            duration_ms=dict(reorder=280, enter=240, bar_and_count=420),
            delay_ms=dict(stagger_step=18, stagger_max_items=6, synchronized_period_switch=0),
            easing='cubic-bezier(0.22, 1, 0.36, 1)',
            spring=None,
            repeat=None,
        ),
        properties=dict(
            max_animated_rows=40,
            session_page_size=100,
            enter_offset_y_px=7,
            min_delta_y_px=0.5,
            bar_min_visible_percent=2,
        ),
        sequence=[
            'capture() 批量读取在列行 top、barScale 与视口内数值快照',
            'DOM 更新后 animateFrom() 派发 280ms FLIP、240ms 错峰入场与 scaleX 进度缩放',
            '数值读数汇总至单次 rollBatch 批处理启动，滚出视口行由 settleOffscreen() 主动结算',
        ],
        mechanism='硬预算门控（`MAX_ANIMATED_BREAKDOWN_ROWS = 40`）+ WAAPI FLIP + 单 rAF 调度多行数字 + GPU `scaleX` 占比条，将布局读取与样式写入严格分层。',
        interrupt='中途再次刷新时 `capture()` 直接读取在途行实时 `getBoundingClientRect().top` 与 `fillWidth / trackWidth` 作为新起点，实现零跳变平滑重定向；目标未变则跳过。',
        accessibility='`reducedMotion()` 开启时 `select()` 返回 `null` 彻底跳过 FLIP，CSS 将 `.bar-fill` 过渡置 `none`。',
        performance='40 行硬上限避免百条会话同步回流风暴；全程仅动 `transform`/`opacity`/`scaleX`，无逐帧布局重排。',
        use='实时排行榜、多模型/多设备用量占比列表与动态权重分布。',
        avoid='超过 40 行同时剧烈重排的巨型表格（应直接走列表虚拟化或本模块内置降级路径）。',
    )

    animation(
        p,
        'topology-waveguide-pulse',
        '仪表盘多设备拓扑波导光束与节点接力扫光',
        'chart-progress',
        [
            ref(TB, 'TRAVEL_END', 'const TRAVEL_END = 0.22;'),
            ref(TB, 'FADE_IN_END', 'const FADE_IN_END = 0.025;'),
            ref(TB, 'BEAM_END', 'const BEAM_END = 0.25;'),
            ref(TB, 'waveState easing', 'const eased = cubicBezierEase(0.32, 0.04, 0.22, 1, lp / TRAVEL_END);'),
            ref(TB, 'waveProfile', 'return Math.pow(Math.sin(Math.PI * Math.pow(u, 0.88)), 1.65);'),
            ref(TB, 'durationMs', 'let durationMs = 2900;'),
            ref(TB, 'rate saturation', 'smoothstep(0, 160, Math.max'),
            ref(DC, '--topo-dur', '--topo-dur: 2.9s;'),
        ],
        effect='在 Dashboard 三列设备→聚合中心→工具拓扑图中，偏态钟形多色波导脉冲沿三次贝塞尔连线以 2.9s 周期掠过，抵达端口瞬间与 CSS 端口放大（1.36×）和卡片边框扫光精准接力，随后在 75% 静默期内自动休眠零重绘。',
        trigger='Dashboard 拓扑视图在视口内可见且存在活跃数据流边（`edges.length > 0`）。',
        start={'local_phase': 0, 'fade_in_end': 0.025, 'origin': 'source port'},
        end={'travel_end': 0.22, 'beam_end': 0.25, 'overshoot_span_ratio': 0.23, 'idle_sleep_share': 0.75},
        timing=dict(
            duration_ms=2900,
            delay_ms=None,
            easing=dict(
                travel='cubic-bezier(0.32, 0.04, 0.22, 1)',
                overshoot_fade='cubic-bezier(0, 0, 0.58, 1)',
                workspace_sweep_css='cubic-bezier(0.35, 0.05, 0.25, 1)',
                port_pulse_css='ease-in-out',
            ),
            spring=None,
            repeat='infinite',
        ),
        properties=dict(
            travel_end_phase=0.22,
            fade_in_end_phase=0.025,
            beam_end_phase=0.25,
            overshoot_span_ratio=0.23,
            profile_skew_exp=0.88,
            profile_power=1.65,
            rate_saturation_tps=160,
            length_scale_range=[0.85, 1.15],
            energy_scale_range=[0.82, 1.12],
            lut_steps=48,
            waveguide_layers=4,
        ),
        sequence=[
            'Canvas 2D 与 CSS 共享 document.timeline.currentTime（2900ms 零漂移同步）',
            '48 段弧长 LUT + 牛顿迭代贝塞尔，4 层同轴描边替代昂贵 shadowBlur（暗底 lighter / 浅底 source-over）',
            'lp=0.22 抵达端口交接给 CSS topoPort*/topoSweep*；lp>0.25 清屏并按 msUntilNextWave() 定时休眠',
        ],
        mechanism='纯 Canvas 2D 弧长参数化波导光束 + CSS `@keyframes` 同源时钟接力；脉冲长度（0.85–1.15×）与能量（0.82–1.12×）按实时 tok/s 经 `smoothstep(0, 160)` 调制；多工具混边采用端点 20% 保色分段避免渐变发灰。',
        interrupt='拓扑更新 `update(nextEdges, view)` 立即取消休眠计时、按最新 DPR（上限 3）重设画布并无缝接入新链路；无活跃边或滚出视口立即停帧。',
        accessibility='`dashboard.css` 在 `data-reduce-motion="on"` 与 `prefers-reduced-motion: reduce` 下彻底关闭全部端口与扫光关键帧，Canvas 层通过 `paused()` 停帧清空脉冲仅留静态连线。',
        performance='用 4 层同轴描边规避 `shadowBlur`、用 75% 休眠间隙与 `IntersectionObserver` 杜绝空刷；高节点数下逐帧线性渐变创建成本待实机基准测试。',
        use='有向数据流图、多设备同步拓扑与 AI Agent 路由监控面板。',
        avoid='无方向力导向大图或需高频手势缩放平移的超大规模画布。',
    )

    animation(
        p,
        'live-rate-sparkline-morph',
        '实时 Token 速率单调保形 SVG 路径插值与脉冲点',
        'chart-progress',
        [
            ref(LR, 'MIN_SPAN_MS', 'const MIN_SPAN_MS = 60_000;'),
            ref(LR, 'TRANSITION_MS', 'const TRANSITION_MS = 500;'),
            ref(LR, 'dot pulse peak', "{ r: '3.55px', opacity: 0.78, offset: 0.38 },"),
            ref(LR, 'dot pulse timing', "], { duration: 480, easing: 'ease-in-out' });"),
            ref(LR, 'bezier inset', 'const inset = (b.x - a.x) * 0.14;'),
            ref(S, 'live-token-rate-flash', 'animation: live-token-rate-flash 620ms cubic-bezier(0.22, 1, 0.36, 1);'),
        ],
        effect='新实时速率采样到达时，折线与填充面积按单调保形三次贝塞尔在 500ms 内平滑左移推演，过期前缀点在到期时刻折叠收束，终点圆点同步升降并伴随 480ms 放大脉冲（2.3→3.55px），页脚闪电图标同步 620ms 轻弹发光。',
        trigger='同源同模式（`speed`/`burn`）下新时间戳采样到达实时速率卡片，或页脚按钮加 `.is-fresh`。',
        start={'vertices': 'live interpolated current curve + expiring prefix points', 'dot_radius_px': 2.3, 'footer_flash_scale': 0.86},
        end={'vertices': 're-mapped monotone cubic Bezier path', 'dot_peak_radius_px': 3.55, 'footer_flash_peak_scale': 1.13},
        timing=dict(
            duration_ms=dict(path_morph=500, dot_pulse=480, dot_idle_fade=450, footer_flash=620),
            delay_ms=None,
            easing=dict(path_morph=None, dot_pulse='ease-in-out', dot_idle_fade='ease-out', footer_flash='cubic-bezier(0.22, 1, 0.36, 1)'),
            spring=None,
            repeat=None,
        ),
        properties=dict(
            min_span_ms=60000,
            bezier_handle_inset_ratio=0.14,
            dot_base_radius_px=2.3,
            dot_peak_radius_px=3.55,
            dot_peak_opacity=0.78,
            dot_peak_offset=0.38,
            idle_fill_opacity=0.55,
        ),
        sequence=[
            '按相邻斜率同号取小值、峰谷归零生成保形手柄（inset = dx * 0.14）',
            '为滑出时间窗的前缀点在原到期时刻插入中间帧并折叠到邻点，保持 SVG C 指令数恒定',
            'WAAPI 同步插值 d: path(...)（500ms）与终点脉冲（480ms），页脚闪电 620ms 柔光提示',
        ],
        mechanism='通过对齐 SVG 路径指令数，使浏览器原生 WAAPI 能直接平滑插值 `d: path(...)`；`path_morph` 未向 WAAPI 显式传入 `easing`，依规范保持 `null` 不凭空改写。',
        interrupt='新采样在 500ms 过渡中途到达时，`displayedVertices()` 按 `line.currentTime` 线性插值重构当前肉眼可见曲线作为新起点，并递减过期点剩余寿命，彻底消除回弹跳帧。',
        accessibility='减动开启时传 `animate = false` 直接 `setAttribute("d", ...)` 并标 `data-rate-motion="off"`；SVG 含 `<desc>` 读屏描述。',
        performance='WAAPI 省去每帧脚本拼串，但 SVG `d` 属性插值仍触发矢量重绘；因画布仅 `144×52px` 面积极小推测开销轻微，需实机核查。',
        use='紧凑尺寸实时 Sparkline、吞吐率/CPU/延迟波形卡片。',
        avoid='包含数百采样点的大面积多序列折线图。',
    )

    animation(
        p,
        'hover-overflow-marquee',
        '恒速悬停溢出文字跑马灯与无障碍手动降级',
        'transition',
        [
            ref(OT, 'duration 100px/s', 'motion.duration = Math.max(240, Math.abs(distance - motion.from) * 10);'),
            ref(OT, 'reduced motion static fallback', "element.classList.toggle('is-overflow-static', prefersReducedMotion());"),
            ref(OT, 'hover start delay', '}, 240);'),
            ref(S, '.fade-overflow.has-overflow-fade', '.fade-overflow.has-overflow-fade {'),
            ref(S, 'fade mask 24px', 'mask-image: linear-gradient(to right, #000 calc(100% - 24px), transparent);'),
        ],
        effect='单行溢出会话名/路径静止时以右侧 24px 柔化渐变裁切；悬停 240ms 后按恒定 100 px/s 阅读速度线性左移至尾部并撤除渐隐遮罩，移出立即复位；减动下自动退化为可手动横向滚动，不滥用易残影的原生 title。',
        trigger='指针 `mouseenter` 溢出元素（`distance > 1px`）驻留 240ms 后开始；`mouseleave` 复位。',
        start={'transform': 'none', 'fade_mask_right_px': 24, 'will_change': 'auto'},
        end={'transform': 'translate3d(-distance px, 0, 0)', 'fade_mask_cleared_at_end': True},
        timing=dict(
            duration_ms=dict(min=240, dynamic_formula='max(240, |distance - from| * 10) (100 px/s)'),
            delay_ms=240,
            easing='linear',
            spring=None,
            repeat=None,
        ),
        properties=dict(ms_per_px=10, fade_mask_width_px=24, overflow_threshold_px=1),
        sequence=[
            'mouseenter 加 .is-hover-reading 并等待 240ms',
            '启动时加 .is-hover-scrolling 才开启 will-change: transform，rAF 线性推演至 -distance',
            '抵达尾端（distance - offset <= 1px）自动隐藏右侧 24px 渐隐遮罩并停帧',
        ],
        mechanism='`WeakMap` 管理包裹节点与运动状态 + `batch()` 批处理读写分离 + `ResizeObserver` 刷新；静止态刻意不设 `translate3d(0,0,0)` 避免长列表常驻多余合成层。',
        interrupt='滑行中容器尺寸或文本改变时，从当前 `offset` 按 100 px/s 重算剩余时长平滑续跑；`mouseleave` 或节点离屏立即清定时器/rAF 并清空内联 `transform`。',
        gesture='减弱动效态（`.is-overflow-static`）启用 `overflow-x: auto`，允许触控板/滚轮手动横滑查看全文。',
        accessibility='`prefersReducedMotion()` 开启时禁止自动滚动且主动移除原生 `title` 属性，改为自主手动滚动查看全文。',
        performance='静止零合成层分配极大节省长列表内存；单行运行中每帧 `update()` 读取 `getBoundingClientRect()` 在高刷屏下有微小同步测量成本，待实机核验。',
        use='高密度窄栏桌面小组件中的超长会话名、模型名与文件路径。',
        avoid='纯触屏移动设备（无悬停交互）或需要常规拖选复制的静态段落。',
    )

    return p
