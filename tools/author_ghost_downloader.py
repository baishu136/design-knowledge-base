"""Pinned-source research data for Ghost Downloader 3 (desktop Qt/Fluent primary). Read-only analysis."""
from build import project, doc, token, source, dump, component, animation

PID = 'ghost-downloader-3'
SHA = '17b7576163af86ffad8d98210b7c6e95df344d3d'
REPO = 'https://github.com/XiaoYouChR/Ghost-Downloader-3'
BASE = 'projects/ghost-downloader-3/'
SCAN_DATE = '2026-12-26'


def build_project():
    p = project(
        PID,
        'source-repositories/ghost-downloader-3-' + SHA[:12],
        REPO,
        SHA,
        '4.7.1',
        ['Windows', 'macOS', 'Linux'],
        ['Python >=3.13', 'PySide6 ~=6.10.3', 'pyside6-fluent-widgets 1.11.3.6 (soft fork)', 'pysidesix-frameless-window 0.8.2', 'Win32 DWM / PyObjC / KWin Shadow'],
        '面向多协议高速下载的跨平台 Fluent Design 桌面工作台：高密度 60px 任务行、系统强调色与三端原生材质适配（Win11 Mica/Acrylic、macOS NSVisualEffectView、Linux KWin 阴影）、不抢焦右下角亚克力弹出栈与插件化 FeaturePack 架构。仓内另含独立 Android Compose 子工程（仅共享 Python 下载内核，不混写进桌面 Token）。',
        dict(
            views=['app/view'],
            platform=['app/platform'],
            features=['features'],
            config=['app/config', 'app/services'],
            android_companion=['android'],
            adrs=['docs/adr'],
        ),
    )
    p.update(
        license='GPL-3.0',
        analysis_date=SCAN_DATE,
        legal=(
            '上游 LICENSE 为 GNU General Public License version 3（Copyright (c) 2023-2026 XiaoYouChR），'
            'README_zh.md 同步声明 GPL v3.0 强传染性许可。摘录、改编须保留来源、修改说明及 GPL-3.0 许可，不可与本库 MIT/Apache/AGPL 标签混用。'
            '外部依赖分别适用其独立许可：PySide6/shiboken6（LGPL-3.0/GPL/商业）、XiaoYouChR/PyQt-Fluent-Widgets 软分叉（GPL-3.0）、'
            'pysidesix-frameless-window（LGPL-3.0）。另注：仓内 android/ 子工程另引入改造自 BiliTools（GPL-3.0）与 Kyant0/AndroidLiquidGlass（Apache-2.0）的组件及 Material Symbols（Apache-2.0），'
            '本轮仅分析桌面端且不分发任何上游源码、二进制或图标资产。'
        ),
        scan_extensions=['.py', '.kt', '.qss', '.xml', '.toml', '.md'],
        extra_patterns={
            'qt-motion': r'QPropertyAnimation|QVariantAnimation|QParallelAnimationGroup|QEasingCurve|QTimer|paintEvent|windowEffect|setAcrylicEffect|setMicaEffect|animateColorAsState|LinearWavyProgressIndicator|CubicBezierEasing'
        },
        omit_source_text=True,
        initial_review=dict(
            branch='main',
            commit=SHA,
            commit_date='2026-12-26T06:53:09Z',
            verified_blobs=910,
            archive_sha256='6a659f55c1b1660f0626f59f2e78e2d080dfdb5e05411e9294be632534309138',
            notes='首次建档即以固定提交按 Git 树校验全部 910 个文件；全部委托给外部 qfluentwidgets 依赖的参数保持 null。',
        ),
        metadata=dict(
            name='Ghost Downloader 3',
            version_source='pyproject.toml + versions.json + app/config/constants.py',
            companion_subproject='android/ (Kotlin + Jetpack Compose + Material 3 Expressive; excluded from desktop tokens)',
            priority_modules=[
                'app/view/cards/task_cards.py',
                'features/http_pack/cards.py',
                'app/platform/desktop_notification.py',
                'app/view/dialogs/task_draft.py',
                'app/view/components/setting_card_group.py',
                'app/view/components/range_slider.py',
                'app/view/components/install_button.py',
                'app/view/components/progress_toast.py',
            ],
            not_portable=[
                'Win32 未公开 SetWindowCompositionAttribute / QUnifiedTimer 私有符号注入与 macOS PyObjC / Linux KWin Wayland 阴影依赖特定操作系统 ABI',
                '外部 pyside6-fluent-widgets 1.11.3.6 分叉库未随本快照 vendor，其内部动画参数（ExpandButton/InfoBar/MaskDialogBase）不作猜测',
                'android/ 子工程采用 Compose Material 3 Expressive 与液态玻璃体系，不得与桌面 Qt/Fluent Token 合并',
            ],
        ),
        boundary=(
            '主分析聚焦桌面端 PySide6 + Fluent Design 架构，覆盖 6 个高价值桌面组件与 6 组真实手写 Qt 动画/补间；'
            '凡委托给外部 pyside6-fluent-widgets 依赖的动画时长与曲线均严格标注为 null。'
            'android/ 独立原生客户端仅作架构定位与 BACKLOG 登记。原项目未安装依赖、未运行实机，全部为 source-verified 静态源码分析；HTML 演示为独立 Web 重写。'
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
            commit_date='2026-12-26T06:53:09Z',
            tree='b2928d7eac68ba295bbef365f6d7e8b15f69956b',
            tree_truncated=False,
            archive=f'https://codeload.github.com/XiaoYouChR/Ghost-Downloader-3/zip/{SHA}',
            bytes=14783547,
            sha256='6a659f55c1b1660f0626f59f2e78e2d080dfdb5e05411e9294be632534309138',
            verified_blobs=910,
            verification='Matched all 910 extracted archive files to Git blob SHA-1 in the recursive GitHub tree. No upstream scripts run.',
        ),
    )

    ref = lambda path, symbol, needle=None: source(p, path, symbol, needle)

    # Core version, license & architecture refs
    r_ver = ref('pyproject.toml', 'version', 'version = "4.7.1"')
    r_adr38 = ref('docs/adr/0038-fork-qfluentwidgets-for-memory-and-startup.md', 'QFW soft fork principles', '四条统一实施原则')
    r_main = ref('app/view/windows/main_window.py', 'MainWindow', 'class MainWindow(MSFluentWindow):')
    r_minsz = ref('app/view/windows/main_window.py', 'MainWindow min size', 'self.setMinimumSize(960, 540)')
    r_winacr = ref('app/view/windows/main_window.py', 'MainWindow Win Acrylic', 'self.windowEffect.setAcrylicEffect(self.winId(), "00000030" if isDark else "FFFFFF30")')
    r_macacr = ref('app/view/windows/main_window.py', 'MainWindow Mac NSVisualEffect', 'visualEffectView.setMaterial_(Cocoa.NSVisualEffectMaterialUnderWindowBackground)')
    r_drop = ref('app/view/windows/main_window.py', 'DropOverlay color', 'bgColor = QColor(0, 0, 0, 128) if isDarkTheme() else QColor(255, 255, 255, 180)')
    r_nav = ref('app/view/windows/main_window.py', 'MainWindow nav layout', 'routeKey="TaskPage", icon=FluentIcon.DOWNLOAD')
    r_srchw = ref('app/view/windows/main_window.py', 'TitleBar search width', 'w = min(360, tb.width() - 300)')
    r_find = ref('app/view/windows/main_window.py', 'Ctrl+F shortcut', 'QShortcut(QKeySequence.StandardKey.Find, self).activated.connect(self._onSearchShortcut)')

    r_accent = ref('app/startup.py', 'setupThemeColor', 'role = QPalette.ColorRole.Highlight if sys.platform == "win32" else QPalette.ColorRole.Accent')
    r_pal = ref('app/platform/application.py', 'ApplicationPaletteChange', 'if e.type() == QEvent.Type.ApplicationPaletteChange:')
    r_nohint = ref('app/platform/application.py', 'PreferNoHinting', 'font.setHintingPreference(QFont.HintingPreference.PreferNoHinting)')
    r_fonts = ref('app/platform/desktop.py', 'buildFontFamilies', 'def buildFontFamilies(locale: QLocale, defaultFamily: str) -> list[str]:')
    r_wfonts = ref('app/platform/desktop.py', 'Windows font chain', 'return ["Segoe UI"] + chain')
    r_dragout = ref('app/platform/desktop.py', 'startFileDrag', 'def startFileDrag(paths: list[Path], source: QWidget) -> None:')
    r_shadow = ref('app/platform/shadow.py', 'KWin shadow layers', 'layers = ((10.0, 5, 0.22), (5.0, 2, 0.12))')
    r_hz = ref('app/platform/windows.py', 'setAnimationFrameRate', 'setTimingInterval(instance(), round(1000 / frameRate))')
    r_tbar = ref('app/platform/taskbar.py', 'addTaskbarButton', 'WS_MINIMIZEBOX, WS_SYSMENU, WS_EX_APPWINDOW = 0x00020000, 0x00080000, 0x00040000')
    r_pack = ref('app/models/pack.py', 'FeaturePack', 'class FeaturePack:')
    r_coro = ref('app/services/coroutine_runner.py', 'CoroutineRunner', 'class CoroutineRunner:')
    r_sig = ref('app/signal.py', 'Signal', 'class Signal:')
    r_clip = ref('app/view/shell/clipboard_listener.py', 'ClipboardListener', 'class ClipboardListener(QObject):')
    r_tray = ref('app/view/shell/tray.py', 'AcrylicMenu', 'class AcrylicMenu(RoundMenu):')
    r_gicon = ref('app/view/shell/tray.py', 'GhostIcon', 'class GhostIcon(FluentIconBase, Enum):')
    r_macst = ref('app/view/shell/mac_status_item.py', 'MacStatusItem', 'class MacStatusItem:')
    r_clean = ref('Ghost-Downloader-3.py', 'onWindowDestroyed cleanup', 'IconBodyLabel.clearCache()')

    r_scroll_w = ref('app/view/components/scroll_area.py', 'SCROLL_BAR_WIDTH', 'SCROLL_BAR_WIDTH = 13')
    r_scroll_m = ref('app/view/components/scroll_area.py', 'PAGE_MARGIN', 'PAGE_MARGIN = 12')
    r_scroll_op = ref('app/view/components/scroll_area.py', 'WA_OpaquePaintEvent', 'widget.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent)')
    r_warn = ref('app/view/components/banners.py', 'WarningBanner dark', 'painter.setBrush(QColor(67, 53, 25))')
    r_md = ref('app/view/components/markdown_viewer.py', 'ALERT_SPECS', 'ALERT_SPECS = {')
    r_tbl = ref('app/view/components/table_view.py', 'TableItemDelegate font', 'self._font = getFont(13)')
    r_trk = ref('app/view/components/track_bar.py', 'TrackButton._drawIcon', 'icon.render(painter, rect, fill="#808080")')
    r_band = ref('app/view/components/band_selector.py', 'BandSelector timer', 'self._autoScrollTimer.setInterval(30)')
    r_oobe_sz = ref('app/view/windows/oobe_window.py', 'OOBE fixed size', 'WINDOW_SIZE = QSize(960, 600)')
    r_oobe_nc = ref('app/view/windows/oobe_window.py', 'NEUTRAL_CHIP_COLORS', 'NEUTRAL_CHIP_COLORS = ("#EFEFEF", "#666666", "#3D3D3D", "#AAAAAA")')
    r_oobe_sc = ref('app/view/windows/oobe_window.py', 'SUCCESS_CHIP_COLORS', 'SUCCESS_CHIP_COLORS = ("#E8F5E9", "#0F7B46", "#1A3A1A", "#4ADE80")')

    # TaskCard & TaskPage
    r_tc_h = ref('app/view/cards/task_cards.py', 'TaskCard.ROW_HEIGHT', 'ROW_HEIGHT = 60')
    r_tc_ring = ref('app/view/cards/task_cards.py', 'ChecksumButton.RING_SIZE', 'RING_SIZE = 16')
    r_tc_sel = ref('app/view/cards/task_cards.py', 'TaskCard selected pen', 'painter.setPen(QPen(themeColor(), 2))')
    r_tc_pbar = ref('app/view/cards/task_cards.py', 'TaskCard progress geometry', 'self.progressBar.setGeometry(4, self.height() - 4, self.width() - 8, 4)')
    r_tp_gap = ref('app/view/pages/task_page.py', 'TaskPage.ROW_SPACING', 'ROW_SPACING = 8')
    r_tp_buf = ref('app/view/pages/task_page.py', 'TaskPage.VIEWPORT_BUFFER', 'VIEWPORT_BUFFER = 5')
    r_tp_sh = ref('app/view/pages/task_page.py', 'TaskCommandBarView shadow', 'shadow.setBlurRadius(35)')
    r_tp_foc = ref('app/view/pages/task_page.py', 'TaskPage._unmountCard focus guard', 'if focused is not None and (focused is card or card.isAncestorOf(focused)):')

    # SegmentedProgressBar
    r_sp_ease = ref('features/http_pack/cards.py', 'SegmentedProgressBar.FILL_EASING', 'FILL_EASING = 0.25')
    r_sp_tmr = ref('features/http_pack/cards.py', 'SegmentedProgressBar timer', 'self._fillTimer.setInterval(16)')
    r_sp_step = ref('features/http_pack/cards.py', 'SegmentedProgressBar step', 'self._fillProgress[start] = shown + (target - shown) * FILL_EASING')
    r_sp_pau = ref('features/http_pack/cards.py', 'SegmentedProgressBar paused color', 'return QColor(252, 225, 0) if isDarkTheme() else QColor(157, 93, 0)')
    r_sp_err = ref('features/http_pack/cards.py', 'SegmentedProgressBar error color', 'return QColor(255, 153, 164) if isDarkTheme() else QColor(196, 43, 28)')
    r_sp_mnt = ref('features/http_pack/cards.py', 'HttpTaskCard._createProgressBar', 'if isinstance(step, HttpTaskStep) and step.canUseRangeRequests and step.fileSize > 0 and step.subworkerCount > 1:')

    # Acrylic PopupStack
    F_POP = 'app/platform/desktop_notification.py'
    r_pop_w = ref(F_POP, 'Popup.WIDTH', 'WIDTH = 364')
    r_pop_m = ref(F_POP, 'Popup.SCREEN_MARGIN', 'SCREEN_MARGIN = 12')
    r_pop_d = ref(F_POP, 'Popup durations', 'ENTER_DURATION, EXIT_DURATION, MOVE_DURATION = 333, 167, 250')
    r_pop_c = ref(F_POP, 'Popup curves', 'ENTER_CURVE, EXIT_CURVE, MOVE_CURVE = toEasingCurve(0, 0, 0, 1), toEasingCurve(1, 0, 1, 1), toEasingCurve(0.55, 0.55, 0, 1)')
    r_pop_acr = ref(F_POP, 'Popup._applyAcrylic', 'self.windowEffect.setAcrylicEffect(self.winId(), "20202030" if isDarkTheme() else "FFFFFF30")')
    r_pop_rm = ref(F_POP, 'Popup SPI_GETCLIENTAREAANIMATION', 'user32.SystemParametersInfoW(SPI_GETCLIENTAREAANIMATION, 0, ctypes.byref(value), 0)')
    r_pop_sw = ref(F_POP, 'Popup swipe threshold', 'if offset > self.width() / 3:')
    r_pop_arr = ref(F_POP, 'PopupStack._arrange', 'for popup in [*reversed([p for p in shown if p.isLongLived]),')
    r_tpop = ref('app/view/shell/task_popup.py', 'TaskPopup', 'class TaskPopup(Popup):')
    r_noti = ref('app/view/shell/notifier.py', 'MAX_SHOWN_TASK_POPUPS', 'MAX_SHOWN_TASK_POPUPS = 3')

    # Dual-mode TaskDraftDialog & TaskDrawer
    r_drf_w = ref('app/view/dialogs/task_draft.py', 'TaskDraftDialog width', 'self.widget.setFixedWidth(700)')
    r_drf_mk = ref('app/view/dialogs/task_draft.py', 'TaskDraftDialog mask color', 'self.setMaskColor(QColor(0, 0, 0, 76))')
    r_drf_db = ref('app/view/dialogs/task_draft.py', 'TaskDraftDialog parse debounce', 'self._parseTimer.setInterval(1000)')
    r_drf_pin = ref('app/view/dialogs/task_draft.py', 'PinButton', 'class PinButton(TitleBarButton):')
    r_dcg_h = ref('app/view/components/card_groups.py', 'DraftCardGroup.CARD_HEIGHT', 'CARD_HEIGHT = 35')
    r_dc_ed = ref('app/view/cards/draft_cards.py', 'DraftCard.nameLabel', 'self.nameLabel = EditableLabel(task.name, self)')
    r_dc_ln = ref('app/view/cards/draft_cards.py', 'DraftCard hairline', 'painter.fillRect(0, 0, self.width(), 1, QColor(0, 0, 0, 96 if isDarkTheme() else 24))')

    r_drw_w = ref('app/view/dialogs/task_drawer.py', 'TaskDrawer.DRAWER_WIDTH', 'DRAWER_WIDTH = 592')
    r_drw_ed = ref('app/view/dialogs/task_drawer.py', 'TaskDrawer.slideEdge', 'slideEdge = Qt.Edge.RightEdge')
    r_drw_hd = ref('app/view/dialogs/task_drawer.py', 'HeaderCard font 20px', 'setFont(self.nameText, 20, QFont.Weight.DemiBold)')
    r_drw_mc = ref('app/view/dialogs/task_drawer.py', 'MATCH_COLORS', 'MATCH_COLORS = ("#0F7B0F", "#6CCB5F")')

    # Collapsible SettingGroup + Nav + LoadingPage
    F_SET = 'app/view/components/setting_card_group.py'
    r_sg_bg = ref(F_SET, 'CollapsibleSettingCardGroup bg', 'return QColor(255, 255, 255, 13 if isDarkTheme() else 170)')
    r_sg_nav = ref(F_SET, 'SettingGroupNav.NAV_WIDTH', 'NAV_WIDTH = 164')
    r_sg_c2 = ref(F_SET, 'CollapsibleSettingCard expandAnim', 'self._expandAnim.setDuration(200)')
    r_sg_col = ref(F_SET, 'CollapsibleSettingCardGroup collapseAnim', 'self._collapseAnim.setDuration(200)')
    r_sg_ang = ref(F_SET, 'ExpandButton initial angle', 'self.expandButton.setAngle(0 if self._collapsed else 180)')
    r_sg_del = ref(F_SET, 'ExpandButton delegated toggle', 'self.expandButton.setExpand(not collapsed)')
    r_set_ld = ref('app/view/pages/setting_page.py', 'LoadingPage', 'class LoadingPage(QWidget):')

    # RangeSlider
    F_RNG = 'app/view/components/range_slider.py'
    r_rg_h = ref(F_RNG, 'RangeSlider.HANDLE_SIZE', 'HANDLE_SIZE = 22')
    r_rg_fs = ref(F_RNG, 'RangeSlider.LABEL_FONT_SIZE', 'LABEL_FONT_SIZE = 12')
    r_rg_pw = ref(F_RNG, 'PreviewPopup.PREVIEW_W', 'PREVIEW_W = 160')
    r_rg_col = ref(F_RNG, 'RangeSlider._labelRects collision', 'if startBX + startW + 2 > endBX:')

    # InstallButton, EditableLabel, ProgressToast
    F_INS = 'app/view/components/install_button.py'
    r_in_dur = ref(F_INS, 'InstallButton spin duration', 'self._spinAni.setDuration(2000)')
    r_in_sz = ref(F_INS, 'InstallButton RING_SIZE', 'RING_SIZE = 16')
    r_in_op = ref(F_INS, 'InstallButton disabled opacity', 'painter.setOpacity(0.3628)')
    r_in_arc = ref(F_INS, 'InstallButton phase2 formula', 'startDeg, spanDeg = 450.0 + 630.0 * (t - 1.0), 180.0 * (2.0 - t)')

    F_LBL = 'app/view/components/labels.py'
    r_lb_ic = ref(F_LBL, 'IconLabelBase._iconCache', '_iconCache: dict[int, QPixmap] = {}')
    r_lb_du = ref(F_LBL, 'EditableLabel underline duration', 'self._underlineAnim.setDuration(150)')
    r_lb_ea = ref(F_LBL, 'EditableLabel OutCubic', 'self._underlineAnim.setEasingCurve(QEasingCurve.Type.OutCubic)')
    r_lb_y = ref(F_LBL, 'EditableLabel baseline +2', 'y = rect.top() + (rect.height() - fm.height()) // 2 + fm.ascent() + 2')

    F_PT = 'app/view/components/progress_toast.py'
    r_pt_h = ref(F_PT, 'ProgressToast.BAR_HEIGHT', 'BAR_HEIGHT = 3')
    r_pt_r = ref(F_PT, 'ProgressToast.CORNER_RADIUS', 'CORNER_RADIUS = 6')
    r_pt_e = ref(F_PT, 'ProgressToast.FILL_EASING', 'FILL_EASING = 0.25')
    r_pt_sn = ref(F_PT, 'ProgressToast snap 0.5', 'if abs(diff) < 0.5:')
    r_pt_dl = ref(F_PT, 'ProgressToast DOWNLOADING color', 'UpdateState.DOWNLOADING: {"light": QColor("#9D5D00"), "dark": QColor("#FCE100")},')
    r_pt_fl = ref(F_PT, 'ProgressToast FAILED color', 'UpdateState.FAILED:      {"light": QColor("#C42B1C"), "dark": QColor("#FF99A4")},')

    r_and_th = ref('android/app/src/main/java/com/xychr/ghostdownloader/ui/theme/Theme.kt', 'Android AppTheme easing', 'EmphasizedDecelerate = CubicBezierEasing(0.05f, 0.7f, 0.1f, 1.0f)')

    # Design language docs
    doc(
        p,
        'design-language/overview.md',
        '''Ghost Downloader 3 桌面端采用 Windows 11 Fluent Design 任务工作台骨架（基于作者窄改造软分叉 `pyside6-fluent-widgets 1.11.3.6`），在 Windows、macOS、Linux 三端保持统一交互结构的同时分别补齐原生窗口材质与系统托盘/进度桥接。

**设计特征**：
1. **高密度任务行**：`60px` 定高卡片配贴底 `4px` 进度条与右侧多态图标操作栏，无冗余装饰背景图。
2. **动态系统强调色**：不硬编码品牌主色，启动及系统色板变更时实时同步 OS 强调色。
3. **非打扰后台工作流**：主窗口支持关闭即销毁释放内存（`WA_DeleteOnClose`），后台通过不抢焦的右下角亚克力弹出栈承接进度与交互。

**平台边界**：仓内 `android/` 目录为独立 Kotlin + Jetpack Compose + Material 3 Expressive 原生客户端（仅通过 Chaquopy 共用 Python 引擎），本条目以桌面 Qt/Fluent 体系为主轴，不混写 Android Token。''',
        [r_ver, r_main, r_tc_h, r_adr38, r_and_th],
    )
    doc(
        p,
        'design-language/colors.md',
        '''全局强调色动态取自操作系统（Windows 读 `QPalette.Highlight`，macOS/Linux 读 `QPalette.Accent`），并监听 `ApplicationPaletteChange` 热同步 `setThemeColor`。明暗模式监听 Qt `colorSchemeChanged`，Windows Mica 切色时延迟刷新 DWM 材质避免闪烁。

**项目显式语义色对（浅色 / 深色）**：
- **暂停/警告琥珀**：`#9D5D00` / `#FCE100`（进度条与更新浮窗），横幅底 `rgb(255,244,206)` / `rgb(67,53,25)`；
- **成功/校验匹配绿**：`#0F7B0F` / `#6CCB5F`（更新就绪与校验比对框），OOBE 徽章 `#E8F5E9/#0F7B46` 与 `#1A3A1A/#4ADE80`；
- **错误/失败珊瑚红**：`#C42B1C` / `#FF99A4`；
- **卡片半透明表面与分割线**：设置组 `rgba(255,255,255,170)` / `rgba(255,255,255,13)`；1px 细线 `rgba(0,0,0,24)` / `rgba(0,0,0,96)`；富文本内建 5 类 GitHub Alerts 色板。''',
        [r_accent, r_pal, r_sp_pau, r_sp_err, r_pt_dl, r_pt_fl, r_drw_mc, r_sg_bg, r_warn, r_md, r_oobe_nc, r_oobe_sc],
    )
    doc(
        p,
        'design-language/typography.md',
        '''启动时 `buildFontFamilies` 根据 `QLocale` 脚本（简中/繁中/港澳/日/韩）自动排布平台 CJK 回退链：Windows 以 `Segoe UI` + `Microsoft YaHei UI` 等为核心，并在 `Application` 初始化显式设置 `QFont.PreferNoHinting` 消除高 DPI 文本字距抖动；macOS 以系统字体 + `PingFang SC/TC/HK` 为主。

基础字号层级委托给 QFluentWidgets，项目显式覆盖的精确字号包括：详情抽屉主标题 `20px DemiBold`、卡片组标题 `15px DemiBold`、可复制正文 `14px`、详情表格 `13px`、区间滑块气泡与草稿报错 `12px`。超长文本由 `ElidedLabel`/`LabelElideFilter` 自动单行截断，仅实际截断时挂载 Tooltip；源码未声明 `tnum` 等宽数字特性。''',
        [r_fonts, r_wfonts, r_nohint, r_drw_hd, r_tbl, r_rg_fs],
    )
    doc(
        p,
        'design-language/spacing.md',
        '''主窗口最小/默认 `960×540`，OOBE 向导固定 `960×600`。标题栏居中搜索框宽 `clamp(200, width-300, 360)`。统一页面边距 `PAGE_MARGIN = 12px`，滚动条外置预留 `SCROLL_BAR_WIDTH = 13px` 保证内容与工具栏右缘齐平。

核心控件几何：任务卡片定高 `60px`（间距 `8px`，底条高 `4px` 缩进 `4px`）；草稿行 `35px`；设置目录宽 `164px`（项高 `32px`）；弹窗宽 `700px`（任务草稿）、`592px`（详情抽屉）、`364px`（弹出栈，内距 `16px`，堆叠间距 `8px`，屏边距 `12px`）。圆角按层次采用 `2px/4px/6px/8px/10px` 及半高全圆角。''',
        [r_minsz, r_oobe_sz, r_scroll_m, r_scroll_w, r_tc_h, r_tp_gap, r_sg_nav, r_pop_w, r_drf_w, r_drw_w, r_rg_h, r_pt_r],
    )
    doc(
        p,
        'design-language/materials.md',
        '''三端窗口原生材质策略完全独立，无自定义背景图功能：
- **Windows**：支持 `Mica`（Win11 默认）/ `MicaAlt` / `Acrylic`（`"00000030"`/`"FFFFFF30"`）/ `Aero` / `None`；Win10 拖动亚克力时借 `WM_ENTERSIZEMOVE`/`WM_EXITSIZEMOVE` 临时切换透明渐变避免拖动掉帧；Win11 弹出栈与托盘菜单启用未公开 `ACCENT_ENABLE_ACRYLICBLURBEHIND`（`"20202030"`/`"FFFFFF30"`）+ DWM 圆角，并铺 `alpha=1` 像素防点击穿透。
- **macOS**：通过 PyObjC 注入 `NSVisualEffectView`（`UnderWindowBackground` + `BehindWindow`）叠 48/255 调色层。
- **Linux**：实色窗口配自研双层高斯 CDF 8 切片外阴影（`layers = ((10.0, 5, 0.22), (5.0, 2, 0.12))`），经 Wayland `org_kde_kwin_shadow_manager` 与 X11 `_KDE_NET_WM_SHADOW` 交由合成器外绘。''',
        [r_winacr, r_macacr, r_shadow, r_pop_acr, r_tray, r_drop, r_drf_mk, r_tp_sh],
    )
    doc(
        p,
        'design-language/icons.md',
        '''主图标复用 QFW `FluentIcon`（经软分叉二进制 `resource.rcc` + 单层 LRU SVG 缓存加载），另在 `IconLabelBase._iconCache` 按主题缓存 `QPixmap` 降低任务行重绘成本。托盘“仪表盘”通过 `GhostIcon` 按 `CompositionMode_SourceIn` 动态着色；macOS 状态栏采用 16px 模板图标配原生 SF Symbols；任务图标实时读取 `QFileIconProvider` 系统文件关联（48×48 / 16×16）；轨道开关未选中图标统一降灰 `#808080`。''',
        [r_gicon, r_lb_ic, r_macst, r_trk],
    )
    doc(
        p,
        'design-language/layout.md',
        '''主窗为 `MSFluentWindow` 左侧窄导航 + 标题栏居中自适应搜索框 + 懒创建 `stackedWidget`。任务页采用顶部过滤/限速/排序工具栏 + 虚拟视口手工绝对定位列表（上下缓冲 `VIEWPORT_BUFFER = 5` 条）+ 底部居中悬浮多选命令栏。

设置页首次进入先展示 `LoadingPage`（居中 56×56 `ProgressRing`）分帧构建所有内建与插件设置组，随后呈现左 `164px` 目录 + 右可折叠卡片组双栏。详情抽屉自右边缘滑入（最大 `592px`）；桌面 `PopupStack` 锚定主屏右下角自底向上排列，长驻任务卡沉底、短时通知叠顶。''',
        [r_nav, r_srchw, r_tp_buf, r_set_ld, r_drw_ed, r_pop_arr],
    )
    doc(
        p,
        'architecture/overview.md',
        '''- **去 Qt 的纯 Python 引擎 + `FeaturePack` 插件系统**：`app/signal.py` 提供纯 Python 弱引用信号使全部 `services`/`models` 与 13 个协议 `features/*_pack/` 脱离 PySide6，桌面与 Android 共用；每个功能包声明解析器、自定义卡片、详情标签与设置组。
- **双线程归属模型**：Qt 主线程负责状态与配置写回，守护线程 `CoroutineRunner`（`winloop`/`uvloop`）运行网络协程，结果经 `QTimer.singleShot(0, ...)` 回投主线程并随控件销毁自动取消在途任务。
- **桌面渲染优化**：① `FastScrollArea` 在滚动瞬间临时置 `WA_OpaquePaintEvent` 实现整物理像素位图平移，仅重绘新露条带；② Win 高刷屏通过 `Qt6Core.dll` 私有符号 `QUnifiedTimer::setTimingInterval` 解除 60FPS 锁；③ 退托盘销毁主窗清缓存并调 `EmptyWorkingSet`。''',
        [r_pack, r_coro, r_sig, r_hz, r_scroll_op, r_clean],
    )
    doc(
        p,
        'interactions/overview.md',
        '''桌面端配备高频效率交互：全局 `Ctrl/Cmd+F` 聚焦搜索、`Ctrl/Cmd+A` 多选、`Delete` 批量删除、`Shift+Click` 范围多选、`Ctrl/Shift+Drag` 矩形框选（`BandSelector` 30ms 自动滚边）；支持双向拖放（拖入链接弹 `DropOverlay`，拖出已完成任务在 Win 调 Shell COM 带系统缩略图拖拽）；`ClipboardListener` 被动捕获链接并防自身复制回环。

**焦点与防误触**：弹出栈声明 `WindowDoesNotAcceptFocus` 绝不抢焦；虚拟列表回收卡片前先清子控件焦点防回滚；详情表格悬停行暂停每秒重排防点偏。

**减动与无障碍边界**：`Popup._animate` 在 Windows 显式读取 `SPI_GETCLIENTAREAANIMATION` 并在关闭系统动画时跳过补间，同时遵循 RTL 与 `SPI_GETMESSAGEDURATION`；但其余手写 Qt 动画未读系统减动开关，且桌面自绘控件缺少键盘焦点环与 `accessibleName`，迁移时须补齐。''',
        [r_find, r_dragout, r_clip, r_pop_rm, r_tp_foc, r_band],
    )

    # 32 design tokens
    tok_rows = [
        ('color.semantic.paused.light', '#9D5D00', 'hex', '浅色暂停/更新下载状态条色', r_sp_pau, 'light'),
        ('color.semantic.paused.dark', '#FCE100', 'hex', '深色暂停/更新下载状态条色', r_pt_dl, 'dark'),
        ('color.semantic.error.light', '#C42B1C', 'hex', '浅色错误进度条与失败提示色', r_sp_err, 'light'),
        ('color.semantic.error.dark', '#FF99A4', 'hex', '深色错误进度条与失败提示色', r_pt_fl, 'dark'),
        ('color.semantic.success.pair', ['#0F7B0F', '#6CCB5F'], 'hex pair', '浅/深就绪进度条与校验匹配边框色', r_drw_mc, 'all'),
        ('color.warning.banner.dark', 'rgb(67, 53, 25)', 'rgb', '深色内联警告横幅背景（浅色 rgb(255,244,206)）', r_warn, 'dark'),
        ('color.surface.settingGroup', 'rgba(255,255,255,170|13)', 'rgba', '可折叠设置卡片组浅/深半透明表面底色', r_sg_bg, 'all'),
        ('color.surface.acrylic.popup', {'light': 'FFFFFF30', 'dark': '20202030'}, 'RRGGBBAA', 'Win11 弹出卡片 Accent Acrylic 混合色', r_pop_acr, 'all'),
        ('color.surface.acrylic.window', {'light': 'FFFFFF30', 'dark': '00000030'}, 'RRGGBBAA', 'Windows 主窗口 Acrylic 混合色', r_winacr, 'all'),
        ('color.overlay.drop', {'light': 'rgba(255,255,255,180)', 'dark': 'rgba(0,0,0,128)'}, 'rgba', '主窗口拖放文件遮罩层底色', r_drop, 'all'),
        ('color.overlay.mask.draft', 'rgba(0, 0, 0, 76)', 'rgba', '任务草稿模态遮罩背景色', r_drf_mk, 'all'),
        ('color.divider.hairline', {'light': 'rgba(0,0,0,24)', 'dark': 'rgba(0,0,0,96)'}, 'rgba', '卡片组与草稿行 1px 分隔线色', r_dc_ln, 'all'),
        ('color.oobe.chip.neutral', ['#EFEFEF', '#666666', '#3D3D3D', '#AAAAAA'], 'hex tuple', 'OOBE 选项图标徽章浅/深背景与前景色', r_oobe_nc, 'all'),
        ('color.oobe.chip.success', ['#E8F5E9', '#0F7B46', '#1A3A1A', '#4ADE80'], 'hex tuple', 'OOBE 完成徽章浅/深背景与前景色', r_oobe_sc, 'all'),
        ('size.window.main.min', [960, 540], 'px', '主窗口最小与默认尺寸', r_minsz, 'all'),
        ('size.window.oobe.fixed', [960, 600], 'px', 'OOBE 首次引导窗口固定尺寸', r_oobe_sz, 'all'),
        ('size.taskCard.height', 60, 'px', '任务列表卡片固定行高 ROW_HEIGHT', r_tc_h, 'all'),
        ('spacing.page.margin', 12, 'px', '页面内容区与工具栏统一外边距 PAGE_MARGIN', r_scroll_m, 'all'),
        ('size.scrollbar.width', 13, 'px', '不透明平移滚动条右侧保留槽宽 SCROLL_BAR_WIDTH', r_scroll_w, 'all'),
        ('spacing.taskList.rowGap', 8, 'px', '任务卡片垂直行间距 ROW_SPACING', r_tp_gap, 'all'),
        ('size.settingNav.width', 164, 'px', '设置页左侧分组导航栏固定宽度 NAV_WIDTH', r_sg_nav, 'all'),
        ('size.popup.width', 364, 'px', '桌面弹出通知与任务卡片固定宽度 WIDTH', r_pop_w, 'all'),
        ('size.dialog.draft.width', 700, 'px', '添加任务草稿对话框主容器宽度', r_drf_w, 'all'),
        ('size.drawer.detail.width', 592, 'px', '任务详情侧边抽屉最大宽度 DRAWER_WIDTH', r_drw_w, 'all'),
        ('size.rangeSlider.handle', 22, 'px', '区间裁剪滑块手柄直径 HANDLE_SIZE', r_rg_h, 'all'),
        ('radius.progressToast', 6, 'px', '更新进度浮窗圆角 CORNER_RADIUS（进度条高 3px）', r_pt_r, 'all'),
        ('typography.table.size', 13, 'px', '详情表格单元格字号', r_tbl, 'all'),
        ('motion.popup.durations', {'enter': 333, 'exit': 167, 'move': 250}, 'ms', '桌面弹出卡片入场、退场与队列重排时长', r_pop_d, 'all'),
        ('motion.popup.curves', {'enter': [0, 0, 0, 1], 'exit': [1, 0, 1, 1], 'move': [0.55, 0.55, 0, 1]}, 'cubic-bezier', '桌面弹出卡片三段式贝塞尔曲线', r_pop_c, 'all'),
        ('motion.progress.easing', {'factor': 0.25, 'interval_ms': 16}, 'ratio/ms', '分段进度条与更新浮窗指数平滑逼近参数', r_sp_ease, 'all'),
        ('motion.settingGroup.collapse', 200, 'ms', '设置卡片组与嵌套卡展开/收起时长（OutCubic）', r_sg_col, 'all'),
        ('motion.editableLabel.underline', 150, 'ms', '可编辑文件名标签悬停下划线滑展时长（OutCubic）', r_lb_du, 'all'),
    ]
    for name, val, unit, use, ref_item, theme in tok_rows:
        token(p, name, val, unit, use, ref_item, theme=theme, origin='original-definition')

    # 6 representative components
    component(
        p,
        'task-card',
        'TaskCard 任务卡片与虚拟多选列表',
        [r_tc_h, r_tc_ring, r_tc_sel, r_tp_buf, r_band],
        use='下载工作台核心列表行，在定高 60px 内承载进度、指标、多态按钮、分热区点击、框选批量操作与拖出文件。',
        structure='TaskCard(CardWidget) 水平排布多选框(23×23)、系统文件图标(48×48)、双行信息列、由 ButtonSpec 动态派生的右侧按钮组（含内嵌 16px 进度环 ChecksumButton）与绝对贴底 4px 进度条；宿主 TaskPage 维护上下 5 条缓冲的手工虚拟视口与底部悬浮 CommandBar。',
        parameters='ROW_HEIGHT 60px、ROW_SPACING 8px、VIEWPORT_BUFFER 5；选中 2px themeColor 描边；校验环 16px/线宽 2px、停止方块 6×6px；每秒刷新一次。',
        states='悬停按文本测宽区分热区（点已完成文件名打开文件、点信息行开抽屉、点空白选中）；支持 Shift+Click 范围选、Ctrl/Shift+Drag 框选与拖出已完成文件；按钮随运行/暂停/完成/校验态自动切换。',
        api='输入 Task 与服务实例；子类借 infoFields/buttons/_createProgressBar() 声明式扩展协议能力；发射 selectionChanged 与 dragRequested。',
        behavior='非活跃任务自动短路跳过重绘；虚拟滚动卸载卡片前先清子焦点防滚跳，且在嵌套弹窗事件循环期间延迟 deleteLater()。',
        migration='用声明式元数据表替代硬编码布局；虚拟列表回收行前务必清焦点；按文字实际宽度区分内容点击与行选择。',
        example='class HttpTaskCard(TaskCard): buttons = [...]; def _createProgressBar(self): return SegmentedProgressBar(step, self)',
        avoid='行高动态多行折行卡片或纯触屏小屏（按钮密集且依赖悬停与右键菜单）。',
        related=[PID + '.animation.segmented-progress-easing'],
    )
    component(
        p,
        'segmented-progress-bar',
        'SegmentedProgressBar 多线程分段进度条',
        [r_sp_ease, r_sp_tmr, r_sp_pau, r_sp_mnt],
        use='可视化 HTTP Range 多线程各分块在文件字节空间上的实时下载区间与相邻融合进度。',
        structure='轻量纯自绘 QWidget，维护以分块起始字节 start 为键的 _fillProgress 字典、合并后连续区间 _spans 与 16ms 补间定时器。',
        parameters='高 4px、全圆角 radius=height/2；16ms 刷新、FILL_EASING 0.25、收敛阈值 1 字节；运行用 themeColor()、暂停琥珀、错误珊瑚红、透明无背景轨。',
        states='运行态、暂停态（pause）、错误态（setError）；首次采样直落目标防闪烁，动态新拆分分块从各自 start 平滑生长，相邻/重叠区间自动合并消缝。',
        api='鸭子类型兼容标准 ProgressBar：setValue(value)、pause()、setError(bool)。',
        behavior='全部分块收敛（target - shown <= 1）自动停表，静态/暂停零 CPU 开销。',
        migration='按分块起始偏移而非数组下标索引动画状态，保证动态窃取分块时不跳变；先合并重叠区间再绘圆角胶囊。',
        example='bar = SegmentedProgressBar(httpStep, card); bar.setValue(progress)',
        avoid='未知总大小的流式下载或超大文件极细分片未设最小可视像素下限的场景。',
        related=[PID + '.animation.segmented-progress-easing'],
    )
    component(
        p,
        'acrylic-popup-stack',
        'PopupStack 桌面亚克力堆叠弹窗',
        [r_pop_w, r_pop_sw, r_tpop, r_noti, r_tbar],
        use='在主窗隐藏于后台时以不抢焦的右下角亚克力卡片呈现下载完成通知、交互请求与独立任务进度。',
        structure='Popup 基类（无边框不获焦顶层窗 + 悬停显露头按钮）派生 NotificationPopup 与 TaskPopup（带 Win 独立 AppUserModelID 与任务栏进度），由 PopupStack 配合 DoNotDisturb 与 1s 限频音效统一排队。',
        parameters='宽 364px、内距 16px、屏边距 12px、间距 8px、圆角 8px；通知默认 5s；最多同时 3 张任务卡；动效 333/167/250ms；Win11 Accent Acrylic "20202030"/"FFFFFF30"。',
        states='悬停显示头按钮并暂停倒计时；水平右滑跟手（>width/3 关闭、>4px 回弹、<=4px 视作点击）；任务完成原地无缝替换为完成通知；勿扰态暂存待释放。',
        api='PopupStack.add(popup, replacing=None)、close(id)；输出 clicked/dismissed/exited/layoutChanged。',
        behavior='声明 WindowDoesNotAcceptFocus 绝不抢焦；长驻任务卡沉底、短时通知叠顶并在溢顶时优先淘汰旧短时通知；Win 读系统动画开关跳过动画。',
        migration='Win11 非激活亚克力浮窗需在客户区铺 alpha=1 防鼠标穿透；长驻交互卡与瞬时通知须分优先级排队。',
        example='stack = PopupStack(dnd, sound.play); stack.add(NotificationPopup(item))',
        avoid='macOS 与 Wayland/XWayland（系统限制客户端绝对定位，须降级原生通知）。',
        related=[PID + '.animation.popup-slide-stack'],
    )
    component(
        p,
        'dual-mode-task-draft-dialog',
        'TaskDraftDialog 双模态任务草稿对话框',
        [r_drf_w, r_drf_db, r_drf_pin, r_dcg_h, r_dc_ed],
        use='统一承接新建、剪贴板、浏览器扩展与拖放链接的异步解析、行内重命名与批量确认，并支持遮罩模态与独立置顶浮窗无损热切换。',
        structure='MessageBoxBase 承载 700px 内容树（AutoSizingEdit + 进度条 + DraftCardGroup 每行 35px + OptionCardGroup），独立态外包 30px 标题栏 FramelessDialog 与自绘 PinButton。',
        parameters='遮罩宽 700px（投影 60px、遮罩 rgba(0,0,0,76)）；解析防抖 1000ms；草稿行 35px（最少展示 5 行）；文件名 EditableLabel 悬停 150ms 下划线且编辑时仅预选主干不含扩展名。',
        states='遮罩态/独立置顶态热切换不重建 DOM 与草稿；解析中显示不确定进度；单条失败展示红色原因与重试按钮；添加失败保留链接不清空。',
        api='showMask()、showStandalone()、addUrls(urls)；确认后提交 TaskDraft 并记录最多 20 条历史目录。',
        behavior='通过 removeWidget/setContent 在遮罩与独立壳间迁移同一内容树；独立态监听 LayoutRequest 自动夹紧屏幕可用高度。',
        migration='将表单内容树与承载壳解耦以实现状态无损切换；文件名行内编辑自动排除扩展名选中区间并支持 Esc 取消。',
        example='dialog = TaskDraftDialog(draft, featureService, categoryService, mainWindow); dialog.showStandalone()',
        avoid='macOS 外部唤醒不走独立无边框窗（先激活主窗再遮罩）；Wayland 隐藏置顶 PinButton。',
        related=[PID + '.animation.editable-label-underline'],
    )
    component(
        p,
        'collapsible-setting-group-nav',
        'CollapsibleSettingCardGroup 设置组与联动目录',
        [r_sg_col, r_sg_nav, r_sg_c2, r_set_ld],
        use='组织系统与插件动态注入的海量设置项，支持手风琴折叠、悬停排序、跨组搜索穿透与左侧锚点目录联动。',
        structure='左侧 164px SettingGroupNav（项高 32px）+ 右侧 FastScrollArea 堆叠 CollapsibleSettingCardGroup；CardPaintFilter 吞掉子卡独立边框融入统一底色，LabelElideFilter 强截超长标题；首次打开由 LoadingPage 分帧构建。',
        parameters='NAV_WIDTH 164px；折叠/展开 200ms OutCubic；展开后解锁 maximumHeight=16777215；常规底色深 rgba(255,255,255,13) / 浅 170；锚点偏移 +36px。',
        states='展开/折叠并持久化；悬停显露 30×30 上移/下移按钮调整组序；搜索过滤自动展开命中组并隐藏空组；目录点击无动画速展并锁住高亮直到滚动到位。',
        api='addSettingCard(card)、setCollapsed(bool, animate)、setSearchText(text)、SettingGroupNav.refresh()；发射 orderChanged。',
        behavior='排序采用先 removeWidget 再 insertWidget 规避 PySide6 悬垂项 Bug；分帧构造彻底避免设置页首帧冻结。',
        migration='区分程序跳转目标与用户手动滚动，防止目录高亮中途闪烁；嵌套子卡统一由容器绘制表面与 1px 分隔线减少视觉层级噪音。',
        example='group = CollapsibleSettingCardGroup("Network", "network"); group.addSettingCard(card); nav.refresh()',
        avoid='移动端窄屏（应折为二级路由列表）或单组内含上百个高频变高子项的列表。',
        related=[PID + '.animation.setting-group-collapse'],
    )
    component(
        p,
        'range-trim-slider',
        'RangeSlider 双柄视频裁剪滑块',
        [r_rg_h, r_rg_pw, r_rg_col, r_rg_fs],
        use='音视频片段下载的时间区间裁剪，在 50px 紧凑高度内整合双柄粗拖、时间戳防碰撞气泡、行内精准输入与悬停帧预览。',
        structure='纯自绘 QWidget（总高 50px：24px 气泡 + 4px 间隙 + 22px 滑柄轨道）配懒创建的无边框 PreviewPopup（164×94px，内图 160×90px）。',
        parameters='HANDLE_SIZE 22px、内芯半径 5px、轨道高 4px；气泡高 24px/字号 12px/圆角 4px；预览图 160×90px、距滑块上方 6px；气泡最小间距 2px。',
        states='点击轨道自动吸附较近手柄，拖动夹紧 min<=start<=end<=max；两气泡间距 <2px 时以中点对称外推再夹紧边界；点击气泡原位弹 56×24 LineEdit；悬停按离散帧索引去重回调预览图。',
        api='setRange(min, max)、setValues(start, end)、setPreviewProvider(fn)；发射 rangeChanged(start, end)。',
        behavior='纯事件驱动零后台定时器；鼠标离开或隐藏立即关闭预览浮窗。',
        migration='双标签防碰撞采用“中点对称外推 + 边界夹紧”两步法零迭代稳定解算；帧预览必须按离散索引去重防止高频解码。',
        example='slider = RangeSlider(formatter=toTime, parser=parseTime); slider.setRange(0, 300); slider.setPreviewProvider(frameAt)',
        avoid='缺乏键盘微调与触屏大热区的无障碍高要求场景（需自行补键盘左右键与大命中区）。',
        related=[],
    )

    # 6 representative Qt desktop animations
    animation(
        p,
        'popup-slide-stack',
        '桌面弹出卡片滑入滑出与队列重排',
        'overlay-toast-motion',
        [r_pop_w, r_pop_m, r_pop_d, r_pop_c, r_pop_rm, r_pop_sw, r_hz],
        effect='新卡片自屏右外侧 333ms 减速滑入右下角，关闭 167ms 加速滑出，队列变动 250ms 垂直重排，右滑未满 1/3 宽度则平滑回弹。',
        trigger='PopupStack.add() 入场、Popup.exit() 退场、队列坐标重排或右滑释放。',
        start={'enter_x': 'targetX + 364 + 12', 'move_or_exit': 'current pos'},
        end={'enter_or_move': 'targetPos', 'exit_x': 'targetX + 364 + 12', 'dismiss_threshold': 'offset > width / 3'},
        timing={
            'duration_ms': {'enter': 333, 'exit': 167, 'move': 250},
            'delay_ms': None,
            'easing': {
                'enter': {'type': 'cubic-bezier', 'parameters': [0, 0, 0, 1]},
                'exit': {'type': 'cubic-bezier', 'parameters': [1, 0, 1, 1]},
                'move': {'type': 'cubic-bezier', 'parameters': [0.55, 0.55, 0, 1]},
            },
            'spring': None,
            'repeat': False,
        },
        properties={'animated_property': 'pos', 'width_px': 364, 'screen_margin_px': 12, 'stack_spacing_px': 8, 'dismiss_ratio_divisor': 3, 'rebound_min_px': 4},
        mechanism='每个 Popup 持有单条 QPropertyAnimation(b"pos") 与三组定制 BezierSpline 曲线；Windows >60Hz 屏通过修改 QUnifiedTimer 间隔解除 60FPS 动画锁。',
        interrupt='每次启动先 moveAnimation.stop() 并从实时 pos 衔接新目标；按下拖动立即停动画交还指针；退场即设 WA_TransparentForMouseEvents 防二次拦截。',
        gesture='单轴向右跟手拖动（左拖钳位 0）；释放 >width/3 提交关闭、(4, width/3] 走 250ms 回弹、<=4px 视作点击。',
        accessibility='Windows 每次播放前查询 SPI_GETCLIENTAREAANIMATION，禁用动画时直接 move() 并以 QTimer(0) 触发完成回调保持生命周期一致；Linux/macOS 未查询。',
        performance='顶层窗口位移不重排布局；Win10 实测 Accent Acrylic 移动掉帧故仅 Win11 启用亚克力，Win10 自动降级实色。',
        use='桌面右下角非抢焦通知与滑动清除卡片队列。',
        avoid='Wayland 环境或高频抖动微型提示。',
    )
    animation(
        p,
        'segmented-progress-easing',
        '多线程分块进度条指数平滑补间',
        'progress-interpolation',
        [r_sp_ease, r_sp_tmr, r_sp_step, r_tc_pbar],
        effect='将 1Hz 采样的离散多线程字节偏移按 16ms 指数逼近（系数 0.25）平滑生长为多段圆角胶囊，接壤区间自动融合。',
        trigger='TaskPage 每 1000ms 刷新调用 setValue() 启动 16ms 补间定时器。',
        start={'first_sample': 'snap to target', 'new_subworker': 'sw.start', 'existing': 'previous shown'},
        end={'each_subworker': 'sw.position (snap when diff <= 1 byte)'},
        timing={
            'duration_ms': None,
            'delay_ms': None,
            'easing': {'type': 'exponential-decay-step', 'factor': 0.25, 'interval_ms': 16, 'snap_threshold_bytes': 1},
            'spring': None,
            'repeat': '16ms tick until all segments settle',
        },
        properties={'fill_easing': 0.25, 'timer_interval_ms': 16, 'snap_threshold_bytes': 1, 'bar_height_px': 4},
        mechanism='每 16ms 执行 shown += (target - shown) * 0.25，过滤完成分块后经 _toMergedSpans() 排序合并重叠字节段，抗锯齿绘制 4px 圆角胶囊。',
        interrupt='天然可中断：网络波动或分块窃取随时改写 target，指数追近无缝贴合，全部收敛自动停表。',
        accessibility='未检查系统减动偏好；减动迁移时应停用定时器直接绘目标值。',
        performance='静态/暂停零开销；大量并发可见下载卡各自持有独立 16ms QTimer，高密度列表迁移宜合用共享帧时钟。',
        use='低频采样但需顺滑连续视觉反馈的多段并发进度条。',
        avoid='要求严格固定闭合时长或与刷新率无关匀速推进的时间轴（本实现固定 16ms 步进未按 dt 校正）。',
    )
    animation(
        p,
        'install-button-spinner',
        '安装按钮内嵌双相伸缩旋转环',
        'button-progress-spinner',
        [r_in_dur, r_in_sz, r_in_op, r_in_arc],
        effect='按钮锁宽隐藏文字并切出 16px 进度环与 6px 停止方块；准备阶段播 2000ms 双相伸缩旋转弧（0°→180°→0°），进入确定进度原地无缝切换顺时针扇弧。',
        trigger='InstallButton.setProgress(progress) 传入 0 或 >=100 且按钮可见。',
        start={'t': 0.0, 'span_deg': 0},
        end={'t': 2.0, 'phase1_peak_span_deg': 180, 'determinate_span': '-progress/100 * 360'},
        timing={'duration_ms': 2000, 'delay_ms': None, 'easing': 'linear QVariantAnimation driving piecewise arc formulas', 'spring': None, 'repeat': 'infinite while indeterminate and visible'},
        properties={'end_value': 2.0, 'ring_size_px': 16, 'stop_size_px': 6, 'stroke_width_px': 2, 'phase1_start_deg': 450.0, 'phase2_start_deg': 630.0, 'disabled_opacity': 0.3628, 'pressed_opacity': 0.786},
        mechanism='QVariantAnimation 2000ms 将 t 从 0 推到 2：前半 t<=1 弧长 180*t、起点 450*t；后半 t>1 起点 450+630*(t-1)、弧长 180*(2-t) 收尾；禁用与按压沿用 WinUI 3 透明度 0.3628 / 0.786。',
        interrupt='收到 0<progress<100 立即停表切确定弧；再次点击取消安装传 None 解锁宽度；hideEvent 门控停机、showEvent 恢复。',
        accessibility='未检查减动开关；宿主动态更新 ToolTip 为“取消安装”并在旁文播报精确百分比。',
        performance='极小 16px 脏矩形纯向量绘制，隐藏自动停机零后台空转。',
        use='就地安装/同步按钮的“等待→确定进度→可取消”闭环反馈。',
        avoid='宽不足 24px 的极窄图标按钮。',
    )
    animation(
        p,
        'setting-group-collapse',
        '设置卡片组高度展开与收起',
        'accordion-collapse',
        [r_sg_c2, r_sg_col, r_sg_ang, r_sg_del],
        effect='点击设置组或嵌套设置卡时容器高度 200ms OutCubic 平滑伸展或折叠至 0，展开后解除高度锁死；右侧箭头旋转委托 QFW ExpandButton。',
        trigger='点击分组标题/箭头、搜索自动展开或点击嵌套折叠卡。',
        start={'maximum_height_px': 0, 'chevron_deg': 0},
        end={'maximum_height_px': 'sizeHint().height() then 16777215', 'chevron_deg': 180},
        timing={
            'duration_ms': {'height': 200, 'chevron_rotation': None},
            'delay_ms': None,
            'easing': {'type': 'qt-out-cubic', 'qt_enum': 'QEasingCurve.Type.OutCubic'},
            'spring': None,
            'repeat': False,
        },
        properties={'animated_property': 'maximumHeight', 'collapsed_height_px': 0, 'expanded_chevron_deg': 180, 'chevron_delegated_to': 'qfluentwidgets.ExpandButton'},
        mechanism='QPropertyAnimation(b"maximumHeight") 驱动 200ms OutCubic 过渡，展开完成回调释放为 QWIDGETSIZE_MAX 以便子项增删；箭头旋转完全委托给外部 ExpandButton，其时长曲线保持 null 不猜测。',
        interrupt='快速反向先 stop() 并以当前实测 height() 为起点折返；目录锚点跳转传 animate=False 瞬时展开以精准计算滚动坐标。',
        accessibility='未检查系统减动偏好；提供 animate=False 编程跳过入口。',
        performance='每帧修改 maximumHeight 触发父垂直布局重排与滚动范围重算，卡片极多时需留意布局开销。',
        use='桌面设置手风琴分组与二次展开配置卡。',
        avoid='高频动态列表或含上百个重型子项的容器。',
    )
    animation(
        p,
        'editable-label-underline',
        '可编辑文件名悬停下划线滑展',
        'hover-affordance',
        [r_lb_du, r_lb_ea, r_lb_y],
        effect='静态呈纯净无框正文，鼠标移入 150ms OutCubic 在文字基线下 2px 处自左向右绘出 1px 下划线提示可点重命名，移出平滑收回。',
        trigger='EditableLabel.enterEvent / leaveEvent。',
        start={'underline_progress': 0.0},
        end={'underline_progress': 1.0},
        timing={'duration_ms': 150, 'delay_ms': None, 'easing': {'type': 'qt-out-cubic', 'qt_enum': 'QEasingCurve.Type.OutCubic'}, 'spring': None, 'repeat': False},
        properties={'animated_property': 'underlineProgress', 'stroke_width_px': 1, 'baseline_offset_px': 2},
        mechanism='通过 Qt @Property(float) underlineProgress 驱动 150ms OutCubic 补间，paintEvent 按比例绘制覆盖可见省略文本宽度的 1px 抗锯齿水平线。',
        interrupt='进出切换 stop() 从实时进度平滑反向；点击切换成 LineEdit 触发 hideEvent 时强制归零，避免编辑结束残留半条线。',
        accessibility='未检查减动且未设键盘 FocusPolicy；迁移时应同时在 :focus-visible 下展现下划线。',
        performance='单条 1px 直线自绘，零布局重排，开销极低。',
        use='高密度草稿/列表中的静默行内重命名字段。',
        avoid='纯触屏界面或需无需悬停即显眼可输入的表单项。',
    )
    animation(
        p,
        'progress-toast-fill',
        '自更新浮窗底部进度线平滑填充',
        'toast-progress-fill',
        [r_pt_h, r_pt_r, r_pt_e, r_pt_sn, r_pt_dl, r_pt_fl],
        effect='右下角 InfoBar 浮窗沿 6px 圆角底边以 16ms 指数逼近（系数 0.25）平滑绘制 3px 语义色进度线（下载琥珀→就绪绿→失败红）。',
        trigger='MainWindow._onUpdateChanged 推送 DOWNLOADING / READY 更新信息。',
        start={'display_progress_pct': 0.0},
        end={'display_progress_pct': 'target (READY 100 / FAILED instant 100)'},
        timing={
            'duration_ms': {'fill': None, 'toast_show_hide': None},
            'delay_ms': None,
            'easing': {'type': 'exponential-decay-step', 'factor': 0.25, 'interval_ms': 16, 'snap_threshold_pct': 0.5, 'toast_delegated_to': 'qfluentwidgets.InfoBar'},
            'spring': None,
            'repeat': '16ms tick until abs(diff) < 0.5',
        },
        properties={'bar_height_px': 3, 'corner_radius_px': 6, 'fill_easing': 0.25, 'timer_interval_ms': 16, 'snap_threshold_pct': 0.5},
        mechanism='每 16ms 执行 _displayProgress += diff * 0.25，误差 <0.5% 即 snap 停表；paintEvent 用 6px 圆角 QPainterPath 裁切底边绘制 3px 实色条；浮窗本体进退场委托外部 InfoBar 记为 null。',
        interrupt='新进度无缝衔接；FAILED 立即停表满格红条；用户关闭置 _isDismissed 静默下载态，到达 READY/FAILED 重新唤出。',
        accessibility='未检查系统减动；标题文案同步显示精确百分比便于非颜色辨识。',
        performance='仅更新期间以 16ms 重绘单个轻量浮窗，收敛或关闭即停表。',
        use='应用自更新、后台导出等非阻塞底部进度提示条。',
        avoid='多条并发进度通知列表。',
    )
    return p
