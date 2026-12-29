"""Stable aliases, engine metadata, and Uiverse-inspired preview portal generator. Never derive codes from sort order."""
from html import escape
from pathlib import Path
import json
import re

from demos import BRANDS, digest, render, STUDIES
from demos.motion import MOTION

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://baishu136.github.io/design-knowledge-base/'
ONLINE = SITE+'previews/#'
CODES = json.loads((ROOT/'previews/codes.json').read_text(encoding='utf8'))
if len(set(CODES.values())) != len(CODES) or any(not re.fullmatch(r'[1-9]\d{3}',c) for c in CODES.values()):
    raise ValueError('Invalid or duplicate preview code')

# Only reuse a component when the animation can be triggered there.
SHARED = {
    'fs-pager-view':dict.fromkeys(['cover-flow', 'cube-turn', 'wheel-orbit', 'stack-spacing', 'zoom-out', 'depth-reveal', 'cross-fade'],'transform-pager'),
    'driver-js':dict.fromkeys(['stage-transfer','blocked-nudge'],'guided-spotlight'),
    'rough-notation':dict.fromkeys(['return-stroke','line-highlight','group-sequence'],'inline-markup'),
    'flutter-slidable':dict.fromkeys(['behind-reveal','stretch-reveal','scroll-reveal','drawer-reveal'],'action-row'),
    'fluid-slider-android':dict.fromkeys(['bubble-lift','metaball-bridge'],'fluid-slider'),
    'paper-onboarding':dict.fromkeys(['point-flood','page-focus','content-exchange'],'intro-pages'),
    'embla-carousel':dict.fromkeys(['snap-seek','edge-return'],'snap-rail'),
    'panzoom':dict.fromkeys(['focal-zoom','step-reset'],'zoom-viewport'),
    'sonner':dict.fromkeys(['stack-unfold','swipe-dismiss'],'toast-stack'),
    'number-flow':dict.fromkeys(['digit-carry','width-reflow'],'number-display'),
    'auto-animate':dict.fromkeys(['retain-position','delayed-add','pinned-remove'],'animated-list'),
    'cherry-studio-app': {'native-bottom-sheet':'bottom-sheet','menu-panel':'menu'},
    'cherry-studio': {'dialog':'dialog','resource-pane':'resource-pane'},
    'mihon': {'adaptive-sheet':'adaptive-sheet','combined-progress':'combined-progress'},
    'droiddeck': {'button-press':'primary-button','focus-glide':'focus-host','page-flood':'card-detail-host','lift-sheet':'lift-hero'},
    'uiverse-galaxy': {
        'pushable-depth-press': 'pushable-3d-button',
        'bubble-toggle-overshoot': 'bubble-icon-toggle',
        'wave-label-underline-reveal': 'wave-label-input',
        'card-3d-y-flip': 'flip-3d-card',
        'checkbox-stroke-ripple': 'svg-ripple-checkbox',
        'tooltip-elastic-popup': 'elastic-popup-tooltip',
    },
    'ui-moments': {
        'ink-bleed-switch': 'ink-switch',
        'detent-spring-dial': 'detent-dial',
        'hold-tremble-confirm': 'hold-confirm',
        'odometer-digit-roll': 'odometer-stepper',
    },
    'ghost-downloader-3': {
        'popup-slide-stack': 'acrylic-popup-stack',
        'segmented-progress-easing': 'segmented-progress-bar',
        'setting-group-collapse': 'collapsible-setting-group-nav',
    },
    'cyime': {
        'choice-bubble-spring-reveal-and-highlight': 'key-choice-bubble-overlay',
        'floating-lock-sweep-and-nudge': 'tri-state-floating-keyboard-container',
        'candidate-rubberband-and-panel-curtain': 'adaptive-candidate-bar',
    },
    'token-monitor': {
        'notch-spring-morph': 'macos-notch-panel',
        'edge-dock-card-spring': 'edge-dock-rail-and-card',
        'live-rate-sparkline-morph': 'live-token-rate-card',
    },
}

# Interactive rendering engine classification for non-HTML-friendly animations & hardware/shader studies.
WEBGL_IDS = {
    'cherry-studio-app.animation.foil-loader',
    'cherry-studio-app.animation.bottom-tab-loupe-shader',
    'droiddeck.animation.inner-gamer',
    'cyime.component.liquid-glass-material-keycap',
    'cyime.animation.keycap-hermite-press-glow',
    'cyime.animation.key-gap-light-network-pulse',
    'token-monitor.animation.recap-particle-theatre',
}
CANVAS_HW_IDS = {
    'token-monitor.animation.topology-waveguide-pulse',
    'token-monitor.animation.activity-skyline-3d',
    'token-monitor.animation.recap-invite-particle-gather',
    'cherry-studio-app.animation.dot-matrix-loaders',
    'cherry-studio.animation.browser-cursor-spring',
    'cherry-studio.animation.painting-skeleton-reveal',
    'droiddeck.animation.frost-freeze-thaw',
    'droiddeck.animation.empty-library-coin-ripple',
    'ui-moments.animation.tide-progress',
    'cyime.component.dual-ink-handwriting-canvas',
    'cyime.component.realtime-caption-bar-and-ribbon',
    'cyime.animation.keyboard-background-motion',
    'cyime.animation.sound-ribbon-spectrum',
    'ghost-downloader-3.component.segmented-progress-bar',
    'ghost-downloader-3.animation.segmented-progress-easing',
    'ghost-downloader-3.animation.install-button-spinner',
    'ghost-downloader-3.component.range-trim-slider',
}

# 允许部分需要展开或作为旗舰画布的卡片占用更大体积（tall: 420px 最小高; wide: 跨 2 列宽 + 356px 最小高）
CARD_SIZES = {
    '9603': 'tall', '1103': 'tall', '3615': 'tall', '4620': 'tall',
    '4101': 'tall', '4105': 'tall', '9101': 'tall', '9103': 'tall',
    '9105': 'tall', '9501': 'tall', '9503': 'tall', '9602': 'tall',
    '9606': 'tall', '3103': 'tall', '4623': 'tall', '2615': 'tall',
    '2617': 'tall', '7632': 'tall',
    '9918': 'wide', '9919': 'wide', '9922': 'wide', '4621': 'wide', '4622': 'wide',
    '9818': 'wide',
}

# 多项共享同一 HTML 演示时的画廊主代表代号（其余同源代号仍保留在 codes.json / index.json，作为 aliases 可搜可直达）
CANONICAL_PICKS = {
    'projects/smooth-option-switcher/animations/primary-glide/examples/switcher.html': '5102',
    'projects/lilt/components/button/examples/demo.html': '6101',
    'projects/lilt/components/list/examples/demo.html': '6110',
}

# 从画廊默认网格中精简剔除的简单/静态/低复杂度独立演示（保留永久代号与文档，仅不占交互画廊席位）
SIMPLE_EXCLUDED_CODES = {
    # Cherry Studio Mobile (6)
    '1102', '1104', '1105', '1611', '1616', '1617',
    # Mihon (4)
    '2102', '2104', '2612', '2618',
    # Cherry Studio Desktop (6)
    '3101', '3104', '3611', '3616', '3617', '3618',
    # DroidDeck (3)
    '4102', '4104', '4107',
    # Lilt (11 项基础静态/单值 OLED 控件，保留 6 组核心弹簧物理演示)
    '6102', '6103', '6104', '6107', '6108', '6109', '6111', '6112', '6114', '6115', '6116',
    # Uiverse Galaxy (4 项简单纯 CSS 开关/输入/复选/气泡，保留 3D/融球/翻转 5 项)
    '7102', '7103', '7105', '7106',
    # UI Moments (1 项基础 range 滑块)
    '8105',
    # Ghost Downloader 3 (2 项简单悬停下划线/单线进度条)
    '9315', '9316',
    # Token Monitor (2 项简单悬浮滚动条/恒速跑马灯)
    '9605', '9917',
}
DARK_STAGE_IDS = {
    'cherry-studio-app.animation.foil-loader',
    'cherry-studio.animation.text-shimmer',
    'cyime.component.liquid-glass-material-keycap',
    'cyime.component.realtime-caption-bar-and-ribbon',
    'cyime.animation.keycap-hermite-press-glow',
    'cyime.animation.key-gap-light-network-pulse',
    'token-monitor.component.edge-dock-rail-and-card',
    'token-monitor.component.macos-notch-panel',
    'token-monitor.component.live-token-rate-card',
    'token-monitor.component.scoped-svg-content-blur',
    'token-monitor.animation.notch-spring-morph',
    'token-monitor.animation.edge-dock-card-spring',
    'token-monitor.animation.topology-waveguide-pulse',
    'token-monitor.animation.live-rate-sparkline-morph',
    'uiverse-galaxy.animation.dual-block-chase-loader',
    'ghost-downloader-3.component.acrylic-popup-stack',
    'ghost-downloader-3.animation.popup-slide-stack',
}
NATIVE_QT_TABS = {
    'ghost-downloader-3.component.acrylic-popup-stack': 'popup-slide-stack',
    'ghost-downloader-3.animation.popup-slide-stack': 'popup-slide-stack',
    'ghost-downloader-3.component.segmented-progress-bar': 'segmented-progress-easing',
    'ghost-downloader-3.animation.segmented-progress-easing': 'segmented-progress-easing',
    'ghost-downloader-3.animation.install-button-spinner': 'install-button-spinner',
    'ghost-downloader-3.component.collapsible-setting-group-nav': 'setting-group-collapse',
    'ghost-downloader-3.animation.setting-group-collapse': 'setting-group-collapse',
    'ghost-downloader-3.animation.editable-label-underline': 'editable-label-underline',
    'ghost-downloader-3.animation.progress-toast-fill': 'progress-toast-fill',
    'ghost-downloader-3.component.task-card': 'segmented-progress-easing',
    'ghost-downloader-3.component.dual-mode-task-draft-dialog': 'editable-label-underline',
    'ghost-downloader-3.component.range-trim-slider': 'segmented-progress-easing',
}

# 按 UI 控件类型全量精确分类（13 类，覆盖全部编号，对标 Uiverse.io 左侧控件目录）
CONTROL_CATEGORIES = [
    '按键',
    '开关',
    '复选与单选',
    '下拉与菜单',
    '卡片',
    '输入框与键盘',
    '滑块与旋钮',
    '加载与进度',
    '弹窗与面板',
    '提示与通知',
    '导航与布局',
    '列表与滚动',
    '文本与视觉',
]

CATEGORY_MAP = {
    'fs-pager-view.component.transform-pager':'导航与布局',
    'fs-pager-view.component.page-indicator':'导航与布局',
    'fs-pager-view.animation.cover-flow':'导航与布局',
    'fs-pager-view.animation.cube-turn':'导航与布局',
    'fs-pager-view.animation.wheel-orbit':'导航与布局',
    'fs-pager-view.animation.stack-spacing':'导航与布局',
    'fs-pager-view.animation.zoom-out':'导航与布局',
    'fs-pager-view.animation.depth-reveal':'导航与布局',
    'fs-pager-view.animation.cross-fade':'导航与布局',
    'driver-js.component.guided-spotlight':'提示与通知',
    'driver-js.animation.stage-transfer':'提示与通知',
    'driver-js.animation.blocked-nudge':'提示与通知',
    'rough-notation.component.inline-markup':'文本与视觉',
    'rough-notation.animation.return-stroke':'文本与视觉',
    'rough-notation.animation.line-highlight':'文本与视觉',
    'rough-notation.animation.group-sequence':'文本与视觉',
    'flutter-slidable.component.action-row':'列表与滚动',
    'flutter-slidable.animation.behind-reveal':'列表与滚动',
    'flutter-slidable.animation.stretch-reveal':'列表与滚动',
    'flutter-slidable.animation.scroll-reveal':'列表与滚动',
    'flutter-slidable.animation.drawer-reveal':'列表与滚动',
    'fluid-slider-android.component.fluid-slider':'滑块与旋钮',
    'fluid-slider-android.animation.bubble-lift':'滑块与旋钮',
    'fluid-slider-android.animation.metaball-bridge':'滑块与旋钮',
    'paper-onboarding.component.intro-pages':'导航与布局',
    'paper-onboarding.animation.point-flood':'导航与布局',
    'paper-onboarding.animation.page-focus':'导航与布局',
    'paper-onboarding.animation.content-exchange':'导航与布局',
    'embla-carousel.component.snap-rail':'导航与布局',
    'embla-carousel.animation.snap-seek':'导航与布局',
    'embla-carousel.animation.edge-return':'导航与布局',
    'panzoom.component.zoom-viewport':'导航与布局',
    'panzoom.animation.focal-zoom':'导航与布局',
    'panzoom.animation.step-reset':'导航与布局',
    'sonner.component.toast-stack':'提示与通知',
    'sonner.animation.stack-unfold':'提示与通知',
    'sonner.animation.swipe-dismiss':'提示与通知',
    'number-flow.component.number-display':'文本与视觉',
    'number-flow.animation.digit-carry':'文本与视觉',
    'number-flow.animation.width-reflow':'文本与视觉',
    'auto-animate.component.animated-list':'列表与滚动',
    'auto-animate.animation.retain-position':'列表与滚动',
    'auto-animate.animation.delayed-add':'列表与滚动',
    'auto-animate.animation.pinned-remove':'列表与滚动',
    # 1. 按键 (Buttons)
    'cherry-studio-app.component.button': '按键',
    'cherry-studio.component.button': '按键',
    'droiddeck.component.primary-button': '按键',
    'droiddeck.animation.button-press': '按键',
    'droiddeck.animation.launch-flood': '按键',
    'lilt.component.button': '按键',
    'lilt.animation.cursor-press': '按键',
    'lilt.animation.hold-confirm': '按键',
    'lilt.animation.busy-result': '按键',
    'mihon.animation.button-elevation': '按键',
    'uiverse-galaxy.component.pushable-3d-button': '按键',
    'uiverse-galaxy.animation.pushable-depth-press': '按键',
    'ui-moments.component.hold-confirm': '按键',
    'ui-moments.animation.hold-tremble-confirm': '按键',
    'ui-moments.animation.like-burst-feedback': '按键',
    'ghost-downloader-3.animation.install-button-spinner': '按键',
    'cherry-studio-app.animation.icon-swap': '按键',

    # 2. 开关 (Switches)
    'cherry-studio-app.component.switch': '开关',
    'uiverse-galaxy.component.bubble-icon-toggle': '开关',
    'uiverse-galaxy.animation.bubble-toggle-overshoot': '开关',
    'ui-moments.component.ink-switch': '开关',
    'ui-moments.animation.ink-bleed-switch': '开关',
    'lilt.component.toggles': '开关',

    # 3. 复选与单选 (Checkboxes & Radios)
    'uiverse-galaxy.component.svg-ripple-checkbox': '复选与单选',
    'uiverse-galaxy.animation.checkbox-stroke-ripple': '复选与单选',
    'lilt.component.checkbox': '复选与单选',
    'lilt.component.radio': '复选与单选',
    'lilt.animation.mark-fill': '复选与单选',
    'lilt.component.chip': '复选与单选',
    'lilt.component.choice': '复选与单选',
    'lilt.animation.chip-fill': '复选与单选',

    # 4. 下拉与菜单 (Dropdowns & Menus)
    'cherry-studio-app.component.menu': '下拉与菜单',
    'cherry-studio-app.animation.menu-panel': '下拉与菜单',
    'cherry-studio.animation.selector-shell': '下拉与菜单',
    'droiddeck.animation.step-out': '下拉与菜单',
    'lilt.component.select': '下拉与菜单',
    'token-monitor.component.accessible-searchable-select': '下拉与菜单',
    'ui-moments.component.radial-menu': '下拉与菜单',
    'smooth-option-switcher.component.billing-menu': '下拉与菜单',
    'smooth-option-switcher.component.plan-switcher': '下拉与菜单',
    'smooth-option-switcher.animation.billing-glide': '下拉与菜单',
    'smooth-option-switcher.animation.primary-glide': '下拉与菜单',
    'smooth-option-switcher.animation.submenu-expand': '下拉与菜单',

    # 5. 卡片 (Cards)
    'uiverse-galaxy.component.flip-3d-card': '卡片',
    'uiverse-galaxy.animation.card-3d-y-flip': '卡片',
    'droiddeck.component.card-detail-host': '卡片',
    'droiddeck.animation.page-flood': '卡片',
    'ghost-downloader-3.component.task-card': '卡片',
    'token-monitor.component.live-token-rate-card': '卡片',
    'token-monitor.animation.live-rate-sparkline-morph': '卡片',
    'mihon.component.collapsible-box': '卡片',
    'mihon.animation.notes-reflow': '卡片',
    'ghost-downloader-3.component.collapsible-setting-group-nav': '卡片',
    'ghost-downloader-3.animation.setting-group-collapse': '卡片',

    # 6. 输入框与键盘 (Inputs & Keyboards)
    'uiverse-galaxy.component.wave-label-input': '输入框与键盘',
    'uiverse-galaxy.animation.wave-label-underline-reveal': '输入框与键盘',
    'cherry-studio.animation.composer-dock': '输入框与键盘',
    'cherry-studio.animation.search-reveal': '输入框与键盘',
    'lilt.component.input': '输入框与键盘',
    'lilt.component.keyboard': '输入框与键盘',
    'ghost-downloader-3.animation.editable-label-underline': '输入框与键盘',
    'cyime.component.tri-state-floating-keyboard-container': '输入框与键盘',
    'cyime.animation.floating-lock-sweep-and-nudge': '输入框与键盘',
    'cyime.component.key-choice-bubble-overlay': '输入框与键盘',
    'cyime.animation.choice-bubble-spring-reveal-and-highlight': '输入框与键盘',
    'cyime.component.adaptive-candidate-bar': '输入框与键盘',
    'cyime.animation.candidate-rubberband-and-panel-curtain': '输入框与键盘',
    'cyime.component.liquid-glass-material-keycap': '输入框与键盘',
    'cyime.component.dual-ink-handwriting-canvas': '输入框与键盘',
    'cyime.animation.keycap-hermite-press-glow': '输入框与键盘',
    'cyime.animation.key-gap-light-network-pulse': '输入框与键盘',
    'cyime.animation.split-keyboard-join-spring': '输入框与键盘',
    'cyime.animation.space-voice-lock-and-bottom-lift-charge': '输入框与键盘',

    # 7. 滑块与旋钮 (Sliders & Dials)
    'cherry-studio-app.animation.effort-slider': '滑块与旋钮',
    'ui-moments.component.detent-dial': '滑块与旋钮',
    'ui-moments.animation.detent-spring-dial': '滑块与旋钮',
    'ui-moments.component.notch-slider': '滑块与旋钮',
    'ui-moments.component.odometer-stepper': '滑块与旋钮',
    'ui-moments.animation.odometer-digit-roll': '滑块与旋钮',
    'ui-moments.animation.swipe-velocity-confirm': '滑块与旋钮',
    'ghost-downloader-3.component.range-trim-slider': '滑块与旋钮',

    # 8. 加载与进度 (Loaders & Progress)
    'cherry-studio-app.animation.foil-loader': '加载与进度',
    'cherry-studio-app.animation.avatar-quota': '加载与进度',
    'mihon.component.combined-progress': '加载与进度',
    'mihon.animation.combined-progress': '加载与进度',
    'droiddeck.animation.logo-throbber': '加载与进度',
    'uiverse-galaxy.animation.dual-block-chase-loader': '加载与进度',
    'ui-moments.animation.paper-fold-loader': '加载与进度',
    'ghost-downloader-3.component.segmented-progress-bar': '加载与进度',
    'ghost-downloader-3.animation.segmented-progress-easing': '加载与进度',
    'ghost-downloader-3.animation.progress-toast-fill': '加载与进度',

    # 9. 弹窗与面板 (Dialogs & Sheets)
    'cherry-studio-app.component.bottom-sheet': '弹窗与面板',
    'cherry-studio-app.animation.native-bottom-sheet': '弹窗与面板',
    'mihon.component.adaptive-sheet': '弹窗与面板',
    'mihon.animation.adaptive-sheet': '弹窗与面板',
    'cherry-studio.component.dialog': '弹窗与面板',
    'cherry-studio.animation.dialog': '弹窗与面板',
    'droiddeck.component.lift-hero': '弹窗与面板',
    'droiddeck.animation.lift-sheet': '弹窗与面板',
    'lilt.component.dialog': '弹窗与面板',
    'lilt.animation.dialog-drop': '弹窗与面板',
    'lilt.component.drawer': '弹窗与面板',
    'lilt.animation.drawer-slide': '弹窗与面板',
    'ghost-downloader-3.component.dual-mode-task-draft-dialog': '弹窗与面板',
    'token-monitor.component.macos-notch-panel': '弹窗与面板',
    'token-monitor.animation.notch-spring-morph': '弹窗与面板',
    'token-monitor.component.scoped-svg-content-blur': '弹窗与面板',

    # 10. 提示与通知 (Tooltips & Toasts)
    'uiverse-galaxy.component.elastic-popup-tooltip': '提示与通知',
    'uiverse-galaxy.animation.tooltip-elastic-popup': '提示与通知',
    'ghost-downloader-3.component.acrylic-popup-stack': '提示与通知',
    'ghost-downloader-3.animation.popup-slide-stack': '提示与通知',
    'lilt.component.toast': '提示与通知',
    'lilt.animation.toast-slide': '提示与通知',
    'cyime.component.realtime-caption-bar-and-ribbon': '提示与通知',

    # 11. 导航与布局 (Navigation & Layout)
    'cherry-studio-app.component.sidebar-column': '导航与布局',
    'cherry-studio.component.resource-pane': '导航与布局',
    'cherry-studio.animation.resource-pane': '导航与布局',
    'cherry-studio.component.sidebar-width-policy': '导航与布局',
    'mihon.component.two-panel': '导航与布局',
    'mihon.animation.reader-bars': '导航与布局',
    'mihon.animation.shared-axis-navigation': '导航与布局',
    'mihon.animation.predictive-back': '导航与布局',
    'droiddeck.component.launcher-layout': '导航与布局',
    'droiddeck.component.tab-strip': '导航与布局',
    'droiddeck.component.focus-host': '导航与布局',
    'droiddeck.animation.focus-glide': '导航与布局',
    'droiddeck.animation.chip-glide': '导航与布局',
    'droiddeck.animation.session-activity': '导航与布局',
    'lilt.animation.page-stack': '导航与布局',
    'token-monitor.component.edge-dock-rail-and-card': '导航与布局',
    'token-monitor.animation.edge-dock-card-spring': '导航与布局',

    # 12. 列表与滚动 (Lists & Scrolling)
    'lilt.component.list': '列表与滚动',
    'lilt.component.list-item': '列表与滚动',
    'lilt.component.scroll': '列表与滚动',
    'lilt.animation.cursor-glide': '列表与滚动',
    'lilt.animation.cursor-leap': '列表与滚动',
    'lilt.animation.scroll-wave': '列表与滚动',
    'lilt.animation.drag-fling': '列表与滚动',
    'cherry-studio.animation.smooth-scroll': '列表与滚动',
    'mihon.animation.fast-scroller': '列表与滚动',
    'token-monitor.component.top-layer-overlay-scrollbar': '列表与滚动',
    'token-monitor.animation.breakdown-flip-reorder': '列表与滚动',

    # 13. 文本与视觉 (Text & Visuals)
    'cherry-studio.animation.text-shimmer': '文本与视觉',
    'cherry-studio.animation.heatmap-entry': '文本与视觉',
    'cherry-studio-app.animation.rotating-text': '文本与视觉',
    'cherry-studio-app.animation.image-zoom': '文本与视觉',
    'droiddeck.component.color-picker': '文本与视觉',
    'droiddeck.animation.inner-gamer': '文本与视觉',
    'lilt.component.label': '文本与视觉',
    'lilt.animation.marquee': '文本与视觉',
    'ui-moments.animation.jelly-directional-stretch': '文本与视觉',
    'token-monitor.animation.numeric-glyph-roll': '文本与视觉',
    'token-monitor.animation.topology-waveguide-pulse': '文本与视觉',
    'token-monitor.animation.hover-overflow-marquee': '文本与视觉',
    # 2026-12-27 扩展批次（24 项高价值复杂动画）
    'cherry-studio-app.animation.bottom-tab-loupe-shader': '导航与布局',
    'cherry-studio-app.animation.dot-matrix-loaders': '加载与进度',
    'mihon.animation.chapter-download-wavy': '加载与进度',
    'mihon.animation.nav-avd-morph': '导航与布局',
    'cherry-studio.animation.browser-cursor-spring': '文本与视觉',
    'cherry-studio.animation.painting-skeleton-reveal': '卡片',
    'droiddeck.animation.frost-freeze-thaw': '卡片',
    'droiddeck.animation.empty-library-coin-ripple': '文本与视觉',
    'droiddeck.animation.drop-sheet': '弹窗与面板',
    'droiddeck.animation.flight-dot-hop': '导航与布局',
    'uiverse-galaxy.animation.crystal-pyramid-3d': '加载与进度',
    'uiverse-galaxy.animation.gooey-liquid-ring': '加载与进度',
    'ui-moments.animation.tide-progress': '加载与进度',
    'ui-moments.animation.leaf-tabs': '导航与布局',
    'ui-moments.animation.pull-cord': '开关',
    'ui-moments.animation.merge-drops': '文本与视觉',
    'ui-moments.animation.elastic-string': '滑块与旋钮',
    'cyime.animation.keyboard-background-motion': '文本与视觉',
    'cyime.animation.sound-ribbon-spectrum': '提示与通知',
    'token-monitor.animation.recap-particle-theatre': '文本与视觉',
    'token-monitor.animation.activity-skyline-3d': '卡片',
    'token-monitor.animation.recap-invite-particle-gather': '文本与视觉',
    'token-monitor.animation.quota-reset-and-ghost-drain': '加载与进度',
    'token-monitor.animation.pointer-drag-reorder-engine': '列表与滚动',
    # 2026-12-27 Uiverse Galaxy 全仓深挖精选（14 项稀缺纯 CSS/SVG 作品: 7620-7633）
    'uiverse-galaxy.animation.spring-blend-tabs': '复选与单选',
    'uiverse-galaxy.animation.paper-plane-send': '按键',
    'uiverse-galaxy.animation.galaxy-starfield-button': '按键',
    'uiverse-galaxy.animation.split-3d-flip-button': '按键',
    'uiverse-galaxy.animation.reduced-motion-trail-switch': '开关',
    'uiverse-galaxy.animation.plus-minus-3d-switch': '开关',
    'uiverse-galaxy.animation.morph-download-pill': '加载与进度',
    'uiverse-galaxy.animation.conic-border-input': '输入框与键盘',
    'uiverse-galaxy.animation.goo-emitter-loader': '加载与进度',
    'uiverse-galaxy.animation.isometric-cube-slide': '加载与进度',
    'uiverse-galaxy.animation.flip-book-loader': '加载与进度',
    'uiverse-galaxy.animation.neon-star-mask-loader': '加载与进度',
    'uiverse-galaxy.animation.command-glow-search': '输入框与键盘',
    'uiverse-galaxy.animation.golden-pass-one-div': '卡片',
}

if set(CATEGORY_MAP) != set(CODES):
    missing = set(CODES) - set(CATEGORY_MAP)
    extra = set(CATEGORY_MAP) - set(CODES)
    raise ValueError(f'Category map mismatch: missing={missing}, extra={extra}')


def classify_entry(key, pid, slug):
    if key in WEBGL_IDS:
        engine = 'webgl2'
    elif pid == 'lilt' or key in CANVAS_HW_IDS:
        engine = 'canvas-hw'
    else:
        engine = 'web-native'

    stage = 'dark'
    cat = CATEGORY_MAP[key]

    native = None
    if key in NATIVE_QT_TABS:
        tab = NATIVE_QT_TABS[key]
        native = {
            'runtime': 'PyQt6',
            'script': 'projects/ghost-downloader-3/native-demos/qt_motion_studio.py',
            'doc': 'projects/ghost-downloader-3/native-demos/README.md',
            'cmd': f'python projects/ghost-downloader-3/native-demos/qt_motion_studio.py --tab {tab}',
            'tab': tab,
        }
    return engine, stage, cat, native


def summarize_timing(spec, kind):
    if kind != 'animation':
        states = spec.get('states')
        if isinstance(states, list) and states:
            return '状态：' + ' / '.join(str(s) for s in states[:5])
        if isinstance(states, dict) and states:
            return '状态：' + ' / '.join(str(k) for k in list(states.keys())[:5])
        return spec.get('purpose', '')[:72]
    timing = spec.get('timing') or {}
    parts = []
    dur = timing.get('duration_ms')
    if isinstance(dur, (int, float)):
        parts.append(f'{int(dur) if float(dur).is_integer() else dur} ms')
    elif isinstance(dur, dict):
        items = [f'{k}:{v}ms' for k, v in list(dur.items())[:3] if v is not None]
        if items:
            parts.append(' / '.join(items))
    elif dur is None:
        parts.append('滚动位置驱动，无固定时长' if spec.get('project')=='fs-pager-view' else '动态物理时长')
    sp = timing.get('spring')
    if isinstance(sp, dict) and sp:
        flat = [f'{k}={v}' for k, v in list(sp.items())[:3] if not isinstance(v, (dict, list)) and v is not None]
        if flat:
            parts.append('Spring(' + ', '.join(flat) + ')')
        else:
            parts.append('Spring(' + ', '.join(list(sp.keys())[:2]) + ')')
    ea = timing.get('easing')
    if isinstance(ea, str) and ea:
        parts.append(ea[:42])
    elif isinstance(ea, dict):
        et = ea.get('type') or ea.get('name') or ea.get('curve')
        if et:
            parts.append(str(et)[:36])
    return ' · '.join(parts) if parts else '见完整规格'


HINTS = {
    'cover-flow':'拖动检查封面旋转与局部退深。',
    'cube-turn':'停在半程，观察共用棱边。',
    'wheel-orbit':'比较正反轮盘和半程亮度。',
    'stack-spacing':'切换重叠与线性，观察页距。',
    'zoom-out':'拨动进度尺 0.15 页，查看缩放下限。',
    'depth-reveal':'检查前景滑出与背页原位放大。',
    'cross-fade':'观察半程两层透明度叠加。',

    'stage-transfer':'点下一步，观察洞口向右移动、提示卡半程切换。',
    'blocked-nudge':'点受阻提示，观察衰减轻摇。开启减少动态时改为闪边。',
    'return-stroke':'点回笔，观察起笔方向。点反向可切换。',
    'line-highlight':'点高亮，观察不同长度的两行文字如何分配时间。',
    'group-sequence':'点接力，先画标题下划线，再标注正文。',
    'behind-reveal':'选固定后点半程，后层位置保持不变。',
    'stretch-reveal':'选伸展后点半程，三项同步分配露出宽度。',
    'scroll-reveal':'选整组后点半程，按钮等宽且同步平移。',
    'drawer-reveal':'选抽屉后点半程，看后面的操作如何遮盖前一项。',
    'bubble-lift':'按住数值条或点抬起，观察超调。松手或点放下看回落。',
    'metaball-bridge':'拖动读数或点演示横拖，观察条与圆之间的连接形状。',
    'point-flood':'点下一页，观察新背景从目标分页点开始扩张。',
    'page-focus':'连续前进再回退，比较旧点填色、扩径与轨道位移。',
    'content-exchange':'左右滑动，比较旧图文的短退场和新内容的长入场。',
    'snap-seek':'右移一页或快速向左拖动。观察选中状态和停稳的时间差。',
    'edge-return':'拖动首尾页越过边界，或点击外拉，观察阻尼和回拉。',
    'focal-zoom':'将鼠标放在图中圆点上滚动，或点定点放大。观察锚点位置。',
    'step-reset':'放大后拖动画面，点击复位同时恢复倍率和位置。',
    'stack-unfold':'悬停通知或按展开，观察不同高度逐层展开。',
    'swipe-dismiss':'向右或向下拖动首条通知。反向拖动只产生阻力。',
    'digit-carry':'点进位，再开启连续模式加 100，观察低位整圈滚动。',
    'width-reflow':'跨过 999 与 1,000，观察千位符与数字区的宽度。',
    'retain-position':'点击任意行置顶，观察其他行如何让位。',
    'delayed-add':'点击插入，留意新行显现与旧行让位的先后。',
    'pinned-remove':'删除一行，观察离场副本和相邻行的移动。',
    'cursor-glide':'按 ↑ ↓ 快速反向，观察反色框的两条边。',
    'cursor-press':'按住 Save 再松开，观察焦点框被压缩。',
    'hold-confirm':'按住 700 ms 或提前松开，比较提交和取消。',
    'busy-result':'取消长按，开启模拟失败并点击 Save，等待结果换位。',
    'scroll-wave':'移动到第五行，观察列表各行到位的先后。',
    'page-stack':'打开详情，按下 Esc 预移，松开返回。',
    'billing-glide':'进入升级方案，在月付与年付之间切换。',
    'primary-glide':'在基础与升级之间切换。',
    'submenu-expand':'激活升级方案，观察计费选项展开。',
    'plan-switcher':'切换主方案，观察选中区域。',
    'billing-menu':'选择升级方案，再切换计费周期。',
    'pushable-depth-press':'悬停、按住再松开按钮，对比 250 ms 悬停预抬、34 ms 按压下陷与 600 ms 回弹。',
    'bubble-toggle-overshoot':'点击气泡开关并反复切换，观察 200 ms 轨道底色与滑块 1.51 弹性过冲及图标互换。',
    'wave-label-underline-reveal':'聚焦输入框并输入内容，观察字母 50 ms 阶梯波浪上浮与中心双线 200 ms 展开。',
    'card-3d-y-flip':'悬停或点击翻转卡片，观察 800 ms 180° Y 轴透视翻转与背面焦点隔离。',
    'checkbox-stroke-ripple':'点击勾选框，观察 400 ms/200 ms 非对称 SVG 描边与 1500 ms 外圈波纹扩散。',
    'tooltip-elastic-popup':'悬停、聚焦或点击触发器，观察 300 ms 回拉过冲气泡弹出，按 Esc 隐藏。',
    'ink-bleed-switch':'点击切换开关，观察 640/460 ms 圆形墨滴蔓延、3 粒墨珠飞溅与 520 ms 滑块弹跳。',
    'detent-spring-dial':'拖动旋钮或按方向键，观察每 27° 档位吸力、22° 橡皮筋与 0.48 s 解析阻尼回弹。',
    'hold-tremble-confirm':'持续按住 1100 ms 确认，观察 55% 起微颤、168→50 px 收缩描勾或提前松手回弹。',
    'odometer-digit-roll':'点击或长按增减数值，观察 420 ms 11 格滚轮同向进位、长按加速与 300 ms 触边轻晃。',
    'popup-slide-stack':'推送或右滑关闭弹窗，观察 333 ms 滑入、167 ms 滑出与 250 ms 队列重排。',
    'segmented-progress-easing':'点击推进或拆分分块，观察 16 ms 指数趋近（0.25）平滑生长与相邻段自动融合。',
    'setting-group-collapse':'点击分组标题或输入检索词，观察 200 ms OutCubic 折叠展开与目录联动。',
    'choice-bubble-spring-reveal-and-highlight':'点击按键或展开长按胶囊，观察 0.8/800 胶囊弹簧展开与 0.7/1000 高亮圆盘追踪。',
    'floating-lock-sweep-and-nudge':'切换悬浮态测试锁边扫掠与锁定误拖，观察 1000/500 ms 对称双弧与 360 ms 三周期拒拖横抖。',
    'candidate-rubberband-and-panel-curtain':'拖动候选条尽头或切换揭幕面板，观察 0.5× 橡皮筋、150 ms 回弹与 240/180 ms 揭幕。',
    'notch-spring-morph':'切换静默/微探头/展开三态，观察欠阻尼展开（0.45/0.62）与临界阻尼收起（0.42/1.0）及 10 px 焦散渐显。',
    'edge-dock-card-spring':'切换停靠轨单元格或悬浮胶囊，观察 0.5 s / 0.86 解析弹簧滑移与 160 ms 幽灵交叉淡入。',
    'live-rate-sparkline-morph':'推送新采样观察 500 ms 单调保形三次贝塞尔路径推进、480 ms 终点脉冲与 620 ms 闪电柔光。',
}


def identify(spec):
    code=CODES[spec['id']]
    spec.update(code=code,display_name=spec['name']+'（'+code+'）')


def animation_preview(p, spec, folder):
    identify(spec)
    key=spec['id']
    pid,_,slug=key.split('.')
    paths=spec.setdefault('example_paths',[])
    for source in sorted((ROOT/folder/'examples').glob('*')):
        if source.suffix in ('.kt','.tsx','.css','.mjs','.go','.html'):
            path=source.relative_to(ROOT).as_posix()
            if path not in paths:
                paths.append(path)
    related=spec.setdefault('related_resources',[])
    if key in MOTION:
        hint,diff,html,css,js=MOTION[key]
        path=folder+'/preview/demo.html'
        engine,stage,_,_=classify_entry(key,pid,slug)
        page=render('frame.html',dict(id=key,title=spec['display_name'],hint=hint,diff=diff,html=html,css=css,js=js,
            project=pid,brand=BRANDS[pid],engine=engine,stage=stage,source=escape(spec['sources'][0]['url']),repo=p['repo'],
            sha=spec['sources'][0]['commit'],short=spec['sources'][0]['commit'][:12],license=p['license']))
        (ROOT/path).parent.mkdir(parents=True,exist_ok=True)
        (ROOT/path).write_bytes(page.encode('utf8'))
        related.append(pid+'.example.motion-'+slug)
    elif slug in SHARED.get(pid,{}):
        component=SHARED[pid][slug]
        path='projects/'+pid+'/components/'+component+'/examples/demo.html'
        related.extend([pid+'.component.'+component,pid+'.example.component-'+component])
    else:
        path=next(v for v in paths if v.endswith('.html'))
    if path not in paths:
        paths.append(path)
    spec['preview_path']=path
    return path


def publish_previews(order, resources, add, dump, write, date):
    entries=[]
    report_path=ROOT/'preview-validation.json'
    evidence=json.loads(report_path.read_text(encoding='utf8')) if report_path.exists() else {}
    recorded=evidence.get('checks',{})
    probe_fresh=evidence.get('probe_sha256')==digest(ROOT/'tools/check-previews.cjs') if (ROOT/'tools/check-previews.cjs').exists() else False
    for r in list(resources):
        if r['resource_type'] not in ('animation','component'):
            continue
        spec=json.loads((ROOT/r['spec_path']).read_text(encoding='utf8'))
        key=r['id']
        pid,kind,slug=key.split('.')
        path=spec['preview_path']
        code=CODES[key]
        if spec['code']!=code or not (ROOT/path).is_file():
            raise ValueError('Invalid preview link: '+key)
        name=spec['display_name']
        r.update(name=name,code=code,preview_path=path,preview_url=ONLINE+code)
        gif_rel=None
        if kind=='animation':
            r.update(source_commit=spec['sources'][0]['commit'],original_stack=spec['dependencies'])
            r['related_resource_ids'].append(pid+'.reference.motion-review')
            gif=f'previews/{pid}/{code}.gif'
            if (ROOT/gif).is_file():
                r['recording_path']=gif
                r['documents'].append(gif)
                gif_rel=f'{pid}/{code}.gif'
        r['keywords'].append(code)
        diff_text=''
        if key in MOTION:
            hint,diff_text,*_=MOTION[key]
            entry=ROOT/path
            test=recorded.get(key,{})
            verified=probe_fresh and test.get('passed') and test.get('sha256')==digest(entry)
            meta=entry.with_name('example.json').relative_to(ROOT).as_posix()
            exid=pid+'.example.motion-'+slug
            status=['original-reimplementation','runtime-verified' if verified else 'unverified']
            scope='Chromium '+evidence['browser']+' · '+test['scope'] if verified else None
            license='Independent Web study. See project LICENSE-NOTES.md for upstream terms.'
            dump(meta,dict(schema_version='1.0',project=pid,animation_id=key,id=exid,name=name,entry_file='demo.html',
                files=['demo.html'],classification='original-reimplementation',license=license,upstream_commit=spec['sources'][0]['commit'],
                upstream_license=spec['license'],scope=hint,differences=diff_text,requirements='本地打开 demo.html，使用现代浏览器。',
                verification=status,runtime_scope=scope,visual_runtime_verified=bool(verified),sources=spec['sources'],
                runtime_evidence='preview-validation.json' if verified else None))
            add(exid,pid,'example',name+' · HTML',hint,r['doc_path'],meta,[path],[key],docs=[r['doc_path'],meta],verification=status)
            resources[-1].update(platforms=['Web'],license=license,upstream_license=spec['license'],runtime_scope=scope)
        else:
            component=path.split('/components/')[-1].split('/')[0] if '/components/' in path else slug
            study=STUDIES.get(pid+'.component.'+component)
            hint=HINTS.get(slug) or (study['hint'] if study else spec.get('purpose',''))
            diff_text=study['diff'] if study else '复用同项目独立 Web 演示。'
        engine,stage,cat,native=classify_entry(key,pid,slug)
        spec_brief=dict(
            timing=spec.get('timing') if kind=='animation' else None,
            properties=spec.get('properties') if kind=='animation' else spec.get('parameters'),
            states=spec.get('states') if kind=='component' else {'start':spec.get('start_state'),'end':spec.get('end_state')},
            accessibility=spec.get('accessibility'),
            dependencies=spec.get('dependencies') or r.get('original_stack') or [],
            source_url=spec['sources'][0]['url'],
        )
        entries.append(dict(
            code=code,id=key,project=pid,brand=BRANDS[pid],type=kind,name=name,hint=hint,path=path,doc=r['doc_path'],
            engine=engine,stage=stage,cat=cat,card_size=CARD_SIZES.get(code),gif=gif_rel,
            summary=summarize_timing(spec,kind),
            license=spec['license'],commit=spec['sources'][0]['commit'][:12],
            diff=diff_text,native=native,spec=spec_brief,
        ))
    entries.sort(key=lambda e:e['code'])
    if {e['id'] for e in entries} != set(CODES):
        raise ValueError('Preview registry and resource catalog disagree')
    # Deduplicate shared-HTML groups for the interactive gallery while preserving every permanent code & alias.
    by_path={}
    for e in entries:
        by_path.setdefault(e['path'],[]).append(e)
    for p,grp in by_path.items():
        if p in CANONICAL_PICKS:
            canon_code=CANONICAL_PICKS[p]
        else:
            comps=[x for x in grp if x['type']=='component']
            canon_code=(comps[0] if comps else grp[0])['code']
        siblings=[x['code'] for x in grp if x['code']!=canon_code]
        show_in_gallery=canon_code not in SIMPLE_EXCLUDED_CODES
        for x in grp:
            x['canonical']=canon_code
            x['aliases']=siblings if x['code']==canon_code else [canon_code]+[c for c in siblings if c!=x['code']]
            x['gallery']=(x['code']==canon_code) and show_in_gallery
    gallery_cnt=sum(1 for e in entries if e['gallery'])
    dup_cnt=sum(len(grp)-1 for grp in by_path.values() if len(grp)>1)
    simple_cnt=len(SIMPLE_EXCLUDED_CODES)
    # Keep index.json compact and schema-friendly while passing rich studio metadata to previews/index.html.
    index_rows=[{k:e[k] for k in ('code','id','project','brand','type','name','hint','path','doc','engine','stage','cat','card_size','gif','summary','license','commit','native','gallery','canonical','aliases') if e.get(k) is not None} for e in entries]
    payload=json.dumps(dict(schema_version='1.0',date=date,entries=index_rows),ensure_ascii=False,indent=2)
    (ROOT/'previews/index.json').write_bytes((payload+'\n').encode('utf8'))
    index=['# 预览引导清单','',
           f'**[打开 Uiverse 风格交互工作台]({SITE})** · 画廊精选展示 **{gallery_cnt}** 组唯一高价值交互演示（已合并去重 {dup_cnt} 项同源条目，并过滤 {simple_cnt} 项简单静态控件；全部 **{len(entries)}** 个永久四位代号仍可通过 `#代号` 或搜索直达）。','',
           f'[下载仓库 ZIP](https://github.com/baishu136/design-knowledge-base/archive/refs/heads/main.zip) 并解压后，双击 [离线预览](index.html) 即可离线体验全部 {gallery_cnt} 组精选交互演示；Windows/macOS/Linux 本地还可通过 PyQt6 启动 [Ghost Downloader 3 原生桌面动效程序](../projects/ghost-downloader-3/native-demos/README.md)。','',
           '已知代号时可在下表找到对应项目，或在 Skill 中执行 `python scripts/kb.py resolve 4615`。另见[代号映射](codes.json)、[完整清单](index.json)和[仓库首页](../README.md)。','',
           '| 项目 | 在线体验 | 组件代号 | 动画代号 | 演示入口数 |','|---|---|---|---|---:|']
    guide='knowledge-base.preview-guide'
    for pid in order:
        group=[e for e in entries if e['project']==pid]
        def span(kind):
            values=[e['code'] for e in group if e['type']==kind]
            return '–'.join([values[0],values[-1]]) if values else '—'
        index.append(f"| [{BRANDS[pid]}]({pid}/README.md) | [打开]({ONLINE}{pid}) | {span('component')} | {span('animation')} | {len(group)} |")
        body=['# '+BRANDS[pid]+' · 交互预览','',
              '[全部项目](../README.md) · [在线体验]('+ONLINE+pid+') · [离线打开](../index.html#'+pid+') · [项目知识库](../../projects/'+pid+'/README.md)','',
              '点击名称或动图即可在线操作。GIF 录自本库独立 Web 演示，经过采样和停帧，不能用于判断原生时长。右侧提供说明及本地文件。']
        for kind,label in [('component','组件'),('animation','动画')]:
            head='| 在线体验 | 如何操作 | 资料 |' if kind=='component' else '| 动图预览 | 在线体验与操作 | 资料 |'
            body+=['','## '+label,'',head,'|---|---|---|']
            for e in group:
                if e['type']==kind:
                    hint=e['hint'].replace('|','&#124;')
                    url=ONLINE+e['code']
                    title=f"[{e['name']}]({url})"
                    file_links=f"[说明](../../{e['doc']}) · [文件](../../{e['path']})"
                    if kind=='animation' and (ROOT/f"previews/{pid}/{e['code']}.gif").is_file():
                        image=f"[![{e['name']} 的独立 Web 演示]({e['code']}.gif)]({url})"
                        body.append(f"| {image} | {title}<br>{hint} | {file_links} |")
                    else:
                        body.append(f"| {title} | {hint} | {file_links} |")
        page=f'previews/{pid}/README.md'
        write(page,'\n'.join(body))
        add(pid+'.reference.previews',pid,'guide',BRANDS[pid]+' 预览清单','按代号定位 HTML 演示和规格',page,
            related=[e['id'] for e in group],verification=['original-reimplementation'])
    write('previews/README.md','\n'.join(index))
    safe_entries=json.dumps(entries,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    html=render('previews.html',dict(entries=safe_entries))
    (ROOT/'previews/index.html').write_bytes(html.encode('utf8'))
    add(guide,'shared','guide','预览引导清单','按项目和四位代号检索所有控件与动画','previews/README.md',
        'previews/index.json',['previews/index.html'],[pid+'.reference.previews' for pid in order],
        ['previews/README.md','previews/codes.json','previews/index.json','previews/index.html'],['original-reimplementation'])
    add('knowledge-base.motion-recordings','shared','reference','Web 演示动图记录','按代号追踪 Chromium 录制动作、HTML 与 GIF 哈希',
        'previews/recordings.json','previews/recordings.json',['tools/record-motion.cjs'],[guide],verification=['original-reimplementation'])
    if report_path.exists():
        add('knowledge-base.preview-validation','shared','reference','预览路径和交互检查','离线 Chromium 路由、代号与交互证据',
            'preview-validation.json','preview-validation.json',['tools/check-previews.cjs'],[guide],verification=['original-reimplementation'])
