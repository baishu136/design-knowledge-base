"""Pinned-source research data for CyIME (Cyletix/CyIME). Read-only analysis."""
from build import project, doc, token, source, dump, component, animation

PID = 'cyime'
SHA = 'd989f28c0360387ee625e99d62989c4d8768835c'
REPO = 'https://github.com/Cyletix/CyIME'
BASE = 'projects/cyime/'
SCAN_DATE = '2026-12-26'


def build_project():
    p = project(
        PID,
        'source-repositories/cyime-' + SHA[:12],
        REPO,
        SHA,
        '1.16.13',
        ['Android'],
        ['Kotlin 2.4.20', 'Jetpack Compose BOM 2026.06.01', 'Material3', 'AGSL RuntimeShader (API 33+)', 'Android Window Blur', 'librime JNI', 'ONNX Runtime / sherpa-onnx'],
        '基于 Rime 引擎的 Android 多形态离线中文输入法：固定/悬浮/分体三态自适应物理尺度、95%+ Compose 配受控原生覆盖层渲染管线、WCAG 4.5:1 自保玻璃与 AGSL 液态透镜材质、实测 Hermite 压弹/键缝光网与无障碍离线实时字幕。',
        dict(
            keyboard=['app/src/main/java/com/kingzcheung/xime/ui/keyboard'],
            themes=['app/src/main/java/com/kingzcheung/xime/ui/theme'],
            caption=['app/src/main/java/com/kingzcheung/xime/ui/caption'],
            handwriting=['app/src/main/java/com/kingzcheung/xime/handwriting'],
            service=['app/src/main/java/com/kingzcheung/xime/service'],
            rime=['app/src/main/java/com/kingzcheung/xime/rime'],
        ),
    )
    p.update(
        license='GPL-3.0',
        analysis_date=SCAN_DATE,
        legal=(
            '上游 LICENSE 为 GNU General Public License version 3（CyIME 自 Xime 2.8.5 GPL-3.0 独立演进）。'
            '分发、摘录或改编源码须遵守 GPL-3.0 开源义务并保留版权与修改说明，不可与 MIT/Apache/AGPL 标签混用。'
            'TRADEMARKS.md 与 README.md 明确限制商标与包名：不得复用 Xime 或 CyIME 名称、Logo、官方应用包名（com.kingzcheung.xime / com.cyletix.cyime）与官方版本号。'
            'AI-NOTICE.md 另声明不改变 GPL-3.0 条款。'
            '离线模型与词库分属各自许可（如 MathWriting 为 CC BY-NC-SA 4.0 禁止商用，Plangothic 字体为 SIL OFL 1.1，librime 为 BSD-3-Clause，sherpa-onnx/PaddleOCR 为 Apache-2.0），'
            '本知识库不分发任何上游源码、词库、字体或模型二进制文件。'
        ),
        scan_extensions=['.kt', '.xml', '.kts', '.toml', '.md'],
        extra_patterns={
            'cyime-motion': r'CyMotion|Animatable|animateFloatAsState|withFrameNanos|withFrameMillis|RuntimeShader|RenderEffect|LiquidLens|keyGlow|KeyGapLight|SplitJoin|spring\(|CubicBezierEasing|PathMeasure'
        },
        omit_source_text=True,
        initial_review=dict(
            branch='main',
            commit=SHA,
            commit_date='2026-12-22T19:58:23Z',
            verified_blobs=3779,
            archive_sha256='42699d7de70bb771487ccd3f758937eda278868e87e4903b735c15dc1a7f08f0',
            notes='首次建档即以固定提交按 Git 树校验全部 3,779 个文件；未显式传入 easing/damping 的 Compose 默认参数保持 null。',
        ),
        metadata=dict(
            name='CyIME',
            version_source='app/build.gradle.kts (versionName 1.16.13 / versionCode 20261638)',
            min_sdk=28,
            target_sdk=35,
            priority_modules=[
                'app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt',
                'app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingKeyboardContainer.kt',
                'app/src/main/java/com/kingzcheung/xime/ui/keyboard/SwipeBubbleOverlay.kt',
                'app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateBar.kt',
                'app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlass.kt',
                'app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt',
                'app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGapLight.kt',
                'app/src/main/java/com/kingzcheung/xime/ui/caption/CallCaptionBar.kt',
            ],
            not_portable=[
                'Android InputMethodService、rootView.overlay Drawable、Window setBackgroundBlurRadius 与三星 SemBlurInfo 强绑定 Android 平台',
                'AGSL RuntimeShader 仅在 Android 13+ (API 33+) 生效，低版本与跨平台须提供轻量描边降级路径',
                '多进程 :asr/:inference/:ocr 与 librime JNI / 离线 ONNX 模型权重不属于可移植 UI 资产',
            ],
        ),
        boundary=(
            '覆盖 CyIME 核心设计语言、32 条源码确认 Token、6 个高价值 UI 组件与 7 组标志性动画/物理手势；'
            '未在源码显式声明的 Compose 默认曲线/阻尼比严格标注 null。'
            '动态背景自适应帧距、蜂窝六边形键盘、实体键盘浮条、Visual Lab 编译器等保留在 BACKLOG。'
            '未编译运行 Android APK，全部条目为 source-verified 静态分析；HTML 演示为独立 Web 重写。'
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
            commit_date='2026-12-22T19:58:23Z',
            tree='4cfb4364dcd72c2a95b264e85602d8b3e1a650ea',
            tree_truncated=False,
            archive=f'https://codeload.github.com/Cyletix/CyIME/zip/{SHA}',
            bytes=99355831,
            sha256='42699d7de70bb771487ccd3f758937eda278868e87e4903b735c15dc1a7f08f0',
            verified_blobs=3779,
            verification='Matched all 3,779 extracted archive files to Git blob SHA-1 in the recursive GitHub tree. No upstream scripts run.',
        ),
    )

    ref = lambda path, symbol, needle=None: source(p, path, symbol, needle)
    X = 'app/src/main/java/com/kingzcheung/xime/'
    TH = X + 'ui/theme/'
    KB = X + 'ui/keyboard/'
    CP = X + 'ui/caption/'
    SV = X + 'service/'
    ST = X + 'settings/'

    # Core motion & theme refs
    r_cm_inst = ref(TH + 'CyMotion.kt', 'CyMotion.INSTANT', 'const val INSTANT = 0')
    r_cm_exit = ref(TH + 'CyMotion.kt', 'CyMotion.EXIT_FAST', 'const val EXIT_FAST = 90')
    r_cm_long = ref(TH + 'CyMotion.kt', 'CyMotion.LONG', 'const val LONG = 240')
    r_cm_lex = ref(TH + 'CyMotion.kt', 'CyMotion.LONG_EXIT', 'const val LONG_EXIT = 180')
    r_cm_ed = ref(TH + 'CyMotion.kt', 'CyMotion.EmphasizedDecelerate', 'val EmphasizedDecelerate = CubicBezierEasing(0.05f, 0.7f, 0.1f, 1.0f)')
    r_cm_md = ref(TH + 'CyMotion.kt', 'CyMotion.MOVE_DAMPING', 'const val MOVE_DAMPING = 0.7f')
    r_cm_ms = ref(TH + 'CyMotion.kt', 'CyMotion.MOVE_STIFFNESS', 'const val MOVE_STIFFNESS = 1000f')
    r_cm_pd = ref(TH + 'CyMotion.kt', 'CyMotion.POP_DAMPING', 'const val POP_DAMPING = 0.8f')
    r_cm_ps = ref(TH + 'CyMotion.kt', 'CyMotion.POP_STIFFNESS', 'const val POP_STIFFNESS = 800f')

    r_pal_soft = ref(TH + 'KeyboardPalette.kt', 'softDarkKeyContainer', 'internal fun softDarkKeyContainer(accent: Color): Color')
    r_pal_mix = ref(TH + 'KeyboardPalette.kt', 'softDarkKeyContainer lerp', 'lerp(Color(0xFF30343C), accent, 0.30f)')
    r_pal_sbl = ref(TH + 'KeyboardPalette.kt', 'SoftBlue accentLight', 'accentLight = Color(0xFF42639C),')
    r_pal_sbd = ref(TH + 'KeyboardPalette.kt', 'SoftBlue accentDark', 'accentDark = Color(0xFFB4CAFA),')
    r_pal_pbk = ref(TH + 'KeyboardPalette.kt', 'PureBlack keyBgDark', 'keyBgLight = Color.White, keyBgDark = Color(0xFF1C1C1E),')
    r_pal_pbf = ref(TH + 'KeyboardPalette.kt', 'PureBlack specialKeyDark', 'specialKeyLight = Color(0xFFD4D4D8), specialKeyDark = Color(0xFF29292B),')
    r_pal_lav = ref(TH + 'KeyboardPalette.kt', 'SoftLavender accent', 'accentLight = Color(0xFF8F73E2), accentDark = Color(0xFFD0BCFF),')
    r_tonal = ref(TH + 'TonalThemes.kt', 'TonalThemes sakura', 'tonal("sakura_pink", "樱花粉黛"')
    r_dyn = ref(TH + 'DynamicThemes.kt', 'DynamicThemes', 'const val THEME_ID = "dynamic"')
    r_cimg = ref(TH + 'CustomImageTheme.kt', 'OVERLAY_ALPHA', 'private const val OVERLAY_ALPHA = 0.72f')
    r_kshp = ref(TH + 'KeyShape.kt', 'ROUNDER_RADIUS', 'private const val ROUNDER_RADIUS = 12')
    r_lgs_st = ref(TH + 'LiquidGlassStrength.kt', 'LiquidGlassStrength.STRONGEST', 'STRONGEST("strongest", "最强", 1.7f')
    r_lgs_ln = ref(TH + 'LiquidGlassStrength.kt', 'LiquidLens STRONGEST', 'LiquidLens(bevelDp = 12f, bendDp = 30f, spread = .16f, visibility = .90f, saturation = 1.4f,')
    r_lgs_cl = ref(TH + 'LiquidGlassStrength.kt', 'LiquidLens class', 'internal class LiquidLens(')
    r_lg_cap = ref(TH + 'LiquidGlass.kt', 'liquidGlassCap', 'internal fun Modifier.liquidGlassCap(cap: Modifier, radius: Dp, highlight: Boolean = true): Modifier')
    r_lg_shd = ref(TH + 'LiquidGlass.kt', 'LiquidLensShader', 'uniform float specularWidth;')
    r_gtf_st = ref(TH + 'GlassTopFeather.kt', 'GLASS_TOP_FEATHER_STEPS', 'internal const val GLASS_TOP_FEATHER_STEPS = 6')
    r_gtf_ht = ref(TH + 'GlassTopFeather.kt', 'GLASS_TOP_FEATHER_HEIGHT', 'internal val GLASS_TOP_FEATHER_HEIGHT = 16.dp')
    r_mat_s = ref(TH + 'CyMaterial.kt', 'materialSurface', 'internal fun Modifier.materialSurface(')
    r_mat_r = ref(TH + 'MaterialRecipes.kt', 'MaterialLevel', 'enum class MaterialLevel { BASE, RAISED, FLOATING }')
    r_bgm = ref(TH + 'KeyboardBackgroundMotion.kt', 'MAX_FRAME_INTERVAL_MS', 'const val MAX_FRAME_INTERVAL_MS = 400L')

    # Keyboard geometry, fonts, visuals, frosted glass
    r_kvp_mx = ref(KB + 'KeyVisualPolicy.kt', 'MaxGapFraction', 'val MaxGapFraction = 0.2f')
    r_kvp_wk = ref(KB + 'KeyVisualPolicy.kt', 'WideKeysGapFactor', 'const val WideKeysGapFactor = 2f / 3f')
    r_kvp_qw = ref(KB + 'KeyVisualPolicy.kt', 'Qwerty gaps', 'gapX = 4.5f, gapY = 5.5f,')
    r_kvp_t9 = ref(KB + 'KeyVisualPolicy.kt', 'T9 gaps', 'gapX = 6f, gapY = 6f,')
    r_geo_mm = ref(KB + 'KeyboardGeometry.kt', 'KEYBOARD_MIN_ROW_MM', 'internal const val KEYBOARD_MIN_ROW_MM = 6.0f')
    r_geo_mh = ref(KB + 'KeyboardGeometry.kt', 'FLOATING_RESIZE_MIN_HEIGHT_DP', 'internal const val FLOATING_RESIZE_MIN_HEIGHT_DP = 244')
    r_fk_pt = ref(KB + 'FrostedKeyColors.kt', 'PRESSED_KEY_TINT', 'internal const val PRESSED_KEY_TINT = 0.14f')
    r_fk_ct = ref(KB + 'FrostedKeyColors.kt', 'GLASS_LABEL_CONTRAST', 'internal const val GLASS_LABEL_CONTRAST = 4.5f')
    r_fk_wp = ref(KB + 'FrostedKeyColors.kt', 'WHITE_GLASS_PANEL_OPACITY', 'internal const val WHITE_GLASS_PANEL_OPACITY = 0.88f')
    r_fk_ha = ref(KB + 'FrostedKeyColors.kt', 'GLASS_HINT_ALPHA', 'internal const val GLASS_HINT_ALPHA = 0.75f')
    r_fnt = ref(KB + 'Fonts.kt', 'CHAI_PUA_FONT', 'private const val CHAI_PUA_FONT = "ChaiPUA-0.2.7-snow.ttf"')
    r_km_lb = ref(KB + 'KeyboardKeyMetrics.kt', 'LabelSize', 'val LabelSize = 18.sp')
    r_km_ic = ref(KB + 'KeyboardKeyMetrics.kt', 'FunctionIconSize', 'val FunctionIconSize = 20.dp')
    r_cs_mx = ref(KB + 'CandidateBarScale.kt', 'CANDIDATE_TEXT_SIZE_MAX_SP', 'internal const val CANDIDATE_TEXT_SIZE_MAX_SP = 44')
    r_cs_bh = ref(KB + 'CandidateBarScale.kt', 'CANDIDATE_BAR_BASE_HEIGHT_DP', 'internal const val CANDIDATE_BAR_BASE_HEIGHT_DP = 44f')
    r_cs_fn = ref(KB + 'CandidateBarScale.kt', 'candidateBarScale', 'internal fun candidateBarScale(panelWidthDp: Float, panelHeightDp: Float): Float')
    r_gh_c = ref(KB + 'GlassTextHalo.kt', 'GLASS_HALO_CORE_RADIUS', 'internal val GLASS_HALO_CORE_RADIUS = 4.dp')
    r_gh_s = ref(KB + 'GlassTextHalo.kt', 'GLASS_HALO_SOFT_RADIUS', 'internal val GLASS_HALO_SOFT_RADIUS = 8.dp')
    r_kb_r = ref(KB + 'KeyButton.kt', 'LocalKeyCornerRadius', 'val LocalKeyCornerRadius = staticCompositionLocalOf { 8.dp }')
    r_kb_fn = ref(KB + 'KeyButton.kt', 'KeyButton', 'fun KeyButton(')
    r_kcr = ref(KB + 'KeyCorners.kt', 'CornerRoute', 'internal enum class CornerRoute { SWIPE, LONG_PRESS, MENU, HIDDEN }')
    r_slf = ref(KB + 'SpaceLanguageFlash.kt', 'HOLD_MS', 'const val HOLD_MS = 1200L')
    r_tbi = ref(KB + 'ToolbarButtonIcon.kt', 'ownPluginButtonIcon', 'internal fun ownPluginButtonIcon(buttonId: String): ImageVector?')

    r_dim_kh = ref(X + 'keyboard/KeyboardDimensions.kt', 'KeyHeight', 'val KeyHeight = 44.dp')
    r_dim_bh = ref(X + 'keyboard/KeyboardDimensions.kt', 'BubbleHeightDown', 'val BubbleHeightDown = 50.dp')
    r_tb_def = ref(X + 'keyboard/ToolbarButton.kt', 'DEFAULT_VISIBLE', 'val DEFAULT_VISIBLE = linkedSetOf(SCHEMA, EMOJI, EDIT, CLIPBOARD, HANDWRITING_LOOKUP, VOICE)')
    r_fgp_br = ref(ST + 'FrostedGlassPreferences.kt', 'blurRadiusDp', 'val blurRadiusDp: Float = 10f,')
    r_set_cs = ref(ST + 'SettingsPreferences.kt', 'DEFAULT_CANDIDATE_TEXT_SIZE', 'const val DEFAULT_CANDIDATE_TEXT_SIZE = 19')

    # Floating, Split, Bubble, Candidate, Handwriting, Caption, Glow, GapLight, VoiceLock, PanelReveal
    r_fl_c = ref(KB + 'FloatingKeyboardContainer.kt', 'FloatingKeyboardCardCorner', 'internal val FloatingKeyboardCardCorner = 16.dp')
    r_fl_fn = ref(KB + 'FloatingKeyboardContainer.kt', 'FloatingKeyboardContainer', 'internal fun FloatingKeyboardContainer(')
    r_fl_ol = ref(KB + 'FloatingLockHandle.kt', 'floatingLockOutline', 'internal fun Modifier.floatingLockOutline(')
    r_fl_lh = ref(KB + 'FloatingLockHandle.kt', 'FLOATING_LOCK_HOLD_MS', 'internal const val FLOATING_LOCK_HOLD_MS = 1000')
    r_fl_uh = ref(KB + 'FloatingLockHandle.kt', 'FLOATING_UNLOCK_HOLD_MS', 'internal const val FLOATING_UNLOCK_HOLD_MS = 500')
    r_fl_qt = ref(KB + 'FloatingLockHandle.kt', 'FLOATING_HOLD_QUIET_MS', 'internal const val FLOATING_HOLD_QUIET_MS = 120')
    r_fl_sh = ref(KB + 'FloatingLockHandle.kt', 'FLOATING_LOCK_SHAKE_MS', 'internal const val FLOATING_LOCK_SHAKE_MS = 360')
    r_fl_dk = ref(KB + 'FloatingDockGesture.kt', 'FLOATING_DOCK_DURATION_MILLIS', 'internal const val FLOATING_DOCK_DURATION_MILLIS = 400L')
    r_fl_hi = ref(KB + 'KeyboardPositionHighlight.kt', 'POSITION_HIGHLIGHT_HOLD_MILLIS', 'internal const val POSITION_HIGHLIGHT_HOLD_MILLIS = 1200L')
    r_fl_rt = ref(KB + 'FloatingRotation.kt', 'FLOATING_ROTATION_SNAP_DEGREES', 'internal const val FLOATING_ROTATION_SNAP_DEGREES = 4f')
    r_fl_rb = ref(KB + 'FloatingRotation.kt', 'floatingRotatedOffsetBounds', 'internal fun floatingRotatedOffsetBounds(')

    r_sp_mw = ref(KB + 'SplitKeyboardGeometry.kt', 'MIN_SCREEN_WIDTH_DP', 'const val MIN_SCREEN_WIDTH_DP = 600')
    r_sp_gp = ref(KB + 'SplitKeyboardGeometry.kt', 'SplitKeyboardGap', 'internal class SplitKeyboardGap {')
    r_sp_jn = ref(KB + 'SplitKeyboardGeometry.kt', 'JOIN_GAP_FRACTION', 'const val JOIN_GAP_FRACTION = 0.08f')
    r_sp_tr = ref(KB + 'SplitKeyboardGeometry.kt', 'JOIN_TRAVEL_FRACTION', 'const val JOIN_TRAVEL_FRACTION = 0.03f')
    r_sp_an = ref(KB + 'SplitJoinMotion.kt', 'SplitJoin spring', 'animationSpec = spring(dampingRatio = 0.64f, stiffness = 480f, visibilityThreshold = 0.001f)')
    r_sp_wd = ref(KB + 'SplitJoinMotion.kt', 'SplitJoin overshoot 0.12', 'val width get() = if (joined) to.width * (1f + (1f - progress) * 0.12f)')

    r_sb_ov = ref(KB + 'SwipeBubbleOverlay.kt', 'KeyboardSwipeBubbleOverlay', 'internal fun KeyboardSwipeBubbleOverlay(')
    r_sb_mt = ref(KB + 'SwipeBubbleOverlay.kt', 'ChoiceBubbleMotion', 'private class ChoiceBubbleMotion(')
    r_sb_pt = ref(KB + 'SwipeBubble.kt', 'paintSwipeBubble', 'internal fun paintSwipeBubble(canvas: android.graphics.Canvas, data: BubbleDrawData)')
    r_sb_dl = ref(KB + 'SwipeBubble.kt', 'PRESS_BUBBLE_RELEASE_DELAY_MS', 'private const val PRESS_BUBBLE_RELEASE_DELAY_MS = 60L')
    r_pb_dr = ref(KB + 'PressBubbleLayer.kt', 'PressBubbleDrawable', 'private class PressBubbleDrawable(private val host: View, private val composeView: View) : Drawable()')

    r_cb_vi = ref(KB + 'CandidateBar.kt', 'CandidateBarVisuals', 'data class CandidateBarVisuals(')
    r_cb_pl = ref(KB + 'CandidatePullGestures.kt', 'PullToExpandCandidates', 'internal fun PullToExpandCandidates(')
    r_cb_rl = ref(KB + 'CandidatePullGestures.kt', 'RubberBand.RELEASE_MS', 'internal const val RELEASE_MS = 150')
    r_cb_rs = ref(KB + 'CandidatePullGestures.kt', 'PULL_RESISTANCE', 'internal const val PULL_RESISTANCE = 0.5f')
    r_cb_fl = ref(KB + 'CandidateFling.kt', 'CANDIDATE_FLING_FRICTION', 'internal const val CANDIDATE_FLING_FRICTION = 4f')
    r_cb_rt = ref(KB + 'ReorderableToolbar.kt', 'TOOLBAR_REORDER_HOLD_MS', 'internal const val TOOLBAR_REORDER_HOLD_MS = 2000L')
    r_pr_rv = ref(KB + 'KeyboardPanelReveal.kt', 'KeyboardPanelReveal', 'translationY = -(1f - p) * 10.dp.toPx()')
    r_pm_hw = ref(KB + 'KeyboardPanelMotion.kt', 'rememberHandwritingExpansion', 'internal fun rememberHandwritingExpansion(')

    r_hw_ly = ref(KB + 'HandwritingKeyboardLayout.kt', 'HandwritingKeyboardLayout', 'fun HandwritingKeyboardLayout(')
    r_hw_st = ref(X + 'handwriting/StrokeRenderer.kt', 'sPenWidthFactor', 'internal fun sPenWidthFactor(pressure: Float): Float = .62f + .72f * pressure.coerceIn(0f, 1f)')

    r_cp_ct = ref(CP + 'CaptionController.kt', 'FONT_SP', 'val FONT_SP = intArrayOf(16, 20, 24, 32, 44)')
    r_cp_st = ref(CP + 'CaptionStyle.kt', 'PanelCorner', 'val PanelCorner = 24.dp')
    r_cp_wn = ref(CP + 'CaptionBarWindow.kt', 'LANDSCAPE_SHARE', 'private const val LANDSCAPE_SHARE = .7f')
    r_cp_sm = ref(CP + 'CaptionBarWindow.kt', 'TOP_SAFE_MARGIN_DP', 'private const val TOP_SAFE_MARGIN_DP = 32f')
    r_cp_br = ref(CP + 'CallCaptionBar.kt', 'CallCaptionBar', 'internal fun CallCaptionBar(')
    r_cp_sr = ref(CP + 'SoundRibbon.kt', 'ATTACK', 'private const val ATTACK = 32f')
    r_cp_pt = ref(CP + 'ProgressiveText.kt', 'CATCH_UP_S', 'private const val CATCH_UP_S = .5f')
    r_cp_tk = ref(CP + 'CaptionFrames.kt', 'CAPTION_TICK_MS', 'internal const val CAPTION_TICK_MS = 33L')

    r_kg_fn = ref(KB + 'KeyGlow.kt', 'keyGlowScale', 'internal fun keyGlowScale(t: Float): Float')
    r_kg_gd = ref(KB + 'KeyGlow.kt', 'KEY_GLOW_DURATION_MS', 'internal const val KEY_GLOW_DURATION_MS = 500')
    r_kg_cd = ref(KB + 'KeyGlow.kt', 'KEY_CAP_DURATION_MS', 'internal const val KEY_CAP_DURATION_MS = 235')
    r_kg_ha = ref(KB + 'KeyGlow.kt', 'KEY_GLOW_HOLD_ALPHA', 'internal const val KEY_GLOW_HOLD_ALPHA = 0.4f')
    r_kg_rl = ref(KB + 'KeyGlow.kt', 'KEY_GLOW_RELEASE_MS', 'internal const val KEY_GLOW_RELEASE_MS = 180')

    r_gl_wv = ref(KB + 'KeyGapLight.kt', 'GAP_LIGHT_WAVE_DP_PER_MS', 'private const val GAP_LIGHT_WAVE_DP_PER_MS = 2.6f')
    r_gl_rs = ref(KB + 'KeyGapLight.kt', 'GAP_LIGHT_RISE_MS', 'private const val GAP_LIGHT_RISE_MS = 190')
    r_gl_sw = ref(KB + 'KeyGapLight.kt', 'GAP_LIGHT_SWEEP_MS', 'private const val GAP_LIGHT_SWEEP_MS = 260')
    r_gl_pr = ref(KB + 'GapLightNet.kt', 'GAP_LIGHT_PRESS_MS', 'internal const val GAP_LIGHT_PRESS_MS = 200')
    r_gl_ts = ref(KB + 'GapLightNet.kt', 'GAP_LIGHT_TAIL_STEPS', 'internal const val GAP_LIGHT_TAIL_STEPS = 5')
    r_gl_vg = ref(KB + 'GapLightNet.kt', 'GAP_LIGHT_VOICE_GLIDE_MS', 'internal const val GAP_LIGHT_VOICE_GLIDE_MS = 80L')

    r_vl_fi = ref(KB + 'SpaceVoiceLock.kt', 'SPACE_VOICE_LOCK_FLASH_IN_MS', 'private const val SPACE_VOICE_LOCK_FLASH_IN_MS = 110')
    r_vl_fo = ref(KB + 'SpaceVoiceLock.kt', 'SPACE_VOICE_LOCK_FLASH_OUT_MS', 'private const val SPACE_VOICE_LOCK_FLASH_OUT_MS = 380')
    r_vl_sp = ref(KB + 'SpaceVoiceLock.kt', 'voiceLock pop spring', 'if (state.holding) spring(dampingRatio = 0.62f, stiffness = 520f) else tween(140, easing = FastOutSlowInEasing),')
    r_vl_lf = ref(KB + 'SpaceVoiceLock.kt', 'voiceLockLeft spring', 'spring(dampingRatio = 0.55f, stiffness = 700f), label = "voiceLockLeft")')
    r_bl_ms = ref(KB + 'BottomLiftFeel.kt', 'BOTTOM_LIFT_SELECT_MS', 'internal const val BOTTOM_LIFT_SELECT_MS = 1_000L')
    r_bl_sp = ref(KB + 'BottomLiftCursorStrip.kt', 'bottomLift select spring', 'animationSpec = if (phase == BottomLiftPhase.SELECT) spring(dampingRatio = 0.45f, stiffness = Spring.StiffnessMedium)')

    r_sv_qt = ref(SV + 'XimeInputMethodService.kt', 'HIDDEN_QUIET_DELAY_MS', 'private const val HIDDEN_QUIET_DELAY_MS = 1_500L')
    r_sv_pk = ref(SV + 'ImeGlassBlurWindow.kt', 'ImeGlassBlurWindow.park', 'private fun park() {')
    r_sv_fb = ref(SV + 'FeedbackManager.kt', 'STALE_SOUND_MS', 'const val STALE_SOUND_MS = 150L')
    r_rm_q = ref(X + 'rime/InputCommandQueue.kt', 'InputCommandQueue', 'class InputCommandQueue(')

    # Design language docs
    doc(
        p,
        'design-language/overview.md',
        '''CyIME 以三星键盘与 Gboard 为交互参照，确立了**「零阻塞打字响应 + 三态物理尺度自适应 + 真光学材质隔离」**三大核心原则：
1. **按下即响应，动画绝不挡输入**：`CyMotion` 明确将按下反馈定为 `INSTANT = 0`，动效只在 `graphicsLayer` 或 `DrawScope` 读取，不重组键帽、不改变命中热区，触摸提交从不等待动画结束。
2. **命中区与视觉区分离**：`pointerInput` 置于视觉内距 `padding` 之前，键格满铺零死区，键帽按 `KeyVisualPolicy` 内缩出清晰键缝。
3. **物理毫米尺度约束**：结合真实物理毫米（`KEYBOARD_MIN_ROW_MM = 6.0f`）与屏幕短边限制固定/悬浮/分体三态最小高度，保证手机、折叠屏与平板的可盲打键距。''',
        [r_cm_inst, r_kvp_mx, r_geo_mm],
    )
    doc(
        p,
        'design-language/colors.md',
        '''所有外观抽象为 `KeyboardColorScheme` 并在渲染期解析为不可变 `KeyboardPalette`（含 10 项语义槽位），同时驱动 Material 3 设置页。内置主题包括：iOS 渐变、黑白（深底纯黑 `#000000`/近黑键 `#1C1C1E`/功能键 `#29292B`）、Android 12+ 莫奈动态取色（深色功能键统一 `lerp(#30343C, accent, 0.30f)`）、薰衣草紫、柔和蓝、6 套 OKLCH 单色相阶梯主题，以及「我的图片」（默认遮罩 `0.72f`、上限 `0.9f`，缺省主色经 16×4 HSL 分桶提色）。

**对比度护栏**：非玻璃按下向字色混合 `0.14f`；玻璃模式强制运行 WCAG AA `4.5:1` 最坏背景（纯白/纯黑双端点）对比度校验 `FrostedGlassConfig.legibleOver`，不达标自动抬升底色与键帽不透明度。''',
        [r_pal_soft, r_pal_mix, r_pal_sbl, r_pal_pbk, r_tonal, r_dyn, r_cimg, r_fk_ct, r_fk_pt],
    )
    doc(
        p,
        'design-language/typography.md',
        '''`AppFonts` 提供四槽位自定义字体（键面/角标/候选/注释），内建 `ChaiPUA-0.2.7-snow.ttf`（五笔字根）与 `cyime_han_ext.ttf`（遍黑体扩展生僻字）；根层将系统 `fontScale` 锁为 `1.0f` 防撑爆网格，由输入法内建缩放控制。

键面基准主字 `18.sp`，大屏按 `1f..1.5f`（量化至 1/8 步长）缩放，长文本按字符宽系数自动缩字；玻璃模式角标不透明度下限保护 `0.75f`。候选词默认 `19sp`（可调 `12..44sp`），超过 `22sp` 整条候选栏通过局部 `LocalDensity` 等比撑高。实时字幕提供适老化五档字号 `[16, 20, 24, 32, 44]sp`。''',
        [r_fnt, r_km_lb, r_cs_mx, r_set_cs, r_fk_ha, r_cp_ct],
    )
    doc(
        p,
        'design-language/spacing.md',
        '''候选栏基准高 `44dp`（大屏上限 `1.25x`），基准键高 `44dp`，按压气泡高 `50dp`，面板标准最小高 `244dp`（物理下限 `6.0mm`/行可放宽至 `160dp`，低于 `244dp` 悬浮键区整体 `0.5..1f` 等比缩放）。

布局族差异化视觉键缝：`Qwerty` `4.5/5.5dp`、`FourteenKey` `5/6dp`、`T9` `6/6dp`；「加宽按键」将横向缝乘 `2/3` 且缝占格总比硬上限 `0.2f`。键帽圆角四档：`ROUNDED` `8dp`、`ROUNDER` `12dp`、`SQUARE` `5dp`、`SHARP` `0dp`；卡片外圆角 `16dp`；实时字幕按钮 `56/64dp`、圆角 `16/24dp`。''',
        [r_dim_kh, r_dim_bh, r_cs_bh, r_geo_mh, r_kvp_qw, r_kvp_t9, r_kvp_wk, r_kshp, r_fl_c, r_cp_st],
    )
    doc(
        p,
        'design-language/materials.md',
        '''四层正交光学管线，严格遵循「只修饰表面、绝不模糊文字与图标」：
1. **背后窗口实时模糊**：`ImeGlassBlurWindow` 在键盘下方独立子窗调用 Android 12+ `setBackgroundBlurRadius` 或三星 `SemBlurInfo`（默认 `10dp`，范围 `0..40dp`）；顶边羽化（`16dp` / `6` 步分级子窗）消除固定键盘上沿割裂线；白色玻璃默认底厚补足至 `0.88f`。
2. **共享离屏底图与三遍盒式模糊**：`KeyboardBackdropHost` 统一窗口坐标系，后台执行 O(W×H) 三遍可分离盒式模糊。
3. **Android 13+ AGSL 液态透镜（`LiquidGlass`）**：三档 `STANDARD`/`STRONG`/`STRONGEST`（最高 `bevel 12dp`、`bend 30dp`、5 采样 RGB 色散 `spread 0.16`、饱和度 `1.4x`，键帽中心提前返回不弯折文字）。
4. **光学配方与无帽文字柔光托底**：`MaterialRecipes` 提供原有/霓光/折面三级深度；无键帽文字（候选栏/工具栏）自动叠加双层 `RenderEffect` 反色柔光托底（`4dp` 核 + `8dp` 软边）达标 4.5:1。''',
        [r_fgp_br, r_gtf_ht, r_gtf_st, r_fk_wp, r_lg_shd, r_lgs_st, r_lgs_ln, r_gh_c, r_gh_s, r_mat_s, r_mat_r],
    )
    doc(
        p,
        'design-language/icons.md',
        '''键面功能图标基准 `20dp` 并与上方提示字执行防碰撞检测。工具栏统一采用 Material `Icons.TwoTone.*` 风格（28 项内置入口，自家 AI 插件也映射 TwoTone 图标消除单字突兀感）；全半角、简繁、深浅模式随状态切换矢量图形。桌面支持 20+ `activity-alias` 多材质/随主题色启动图标与独立字幕入口图标。''',
        [r_km_ic, r_tb_def, r_tbi],
    )
    doc(
        p,
        'design-language/layout.md',
        '''支持固定、悬浮、分体三态键盘形态：
- **固定态**：支持宽度/偏移与单手侧栏（`220ms` 换边），平板顶边上拉可脱壳变悬浮；
- **悬浮态**：全屏透明宿主上的独立卡片，零重组拖拽、四角亮标缩放、`±90°` 绕心旋转（`4°` 吸附、12 横带近似斜边可触区）、贴底 `400ms` 形变回归；
- **分体态**：屏宽 `>= 600dp` 或折叠屏竖折痕启用，中缝 `5%..60%` 可调，采用 `BlendMode.Clear` 挖空底色并让出真实窗口触摸与模糊窗。
实时字幕浮条横屏占 `70%` 居中、竖屏满宽，静音时缩为右下角 `QuietPill` 胶囊释放触摸。''',
        [r_fl_fn, r_fl_rt, r_sp_mw, r_cp_wn, r_cp_sm],
    )
    doc(
        p,
        'architecture/overview.md',
        '''- **95%+ Compose + 7 处受控原生 View 边界**：键盘、面板、候选栏、字幕与设置均用 Compose；仅根触摸拦截容器、窗口模糊子窗、`rootView.overlay` 按压浮标、直启锁屏密码、手写笔低延迟墨迹、OCR 相机预览与工具表单 `EditText` 使用原生 View。
- **单线程 FIFO 引擎与四进程隔离**：专用线程 `"key-process"` 经无界 `Channel` 串行驱动 Rime JNI；语音（`:asr`）、ONNX 手写/联想（`:inference`）、拍照识字（`:ocr`）各占独立进程隔离崩溃与内存。
- **激进后台省电**：键盘隐藏 `1500ms` 后主动将 `LifecycleRegistry` 降至 `CREATED` 停 Compose 帧钟；模糊子窗 `park()` 复用省去 ~145ms 重建开销；实时字幕锁 `33ms`（30Hz），动态背景自适应放慢至 `50..400ms`。''',
        [r_rm_q, r_sv_qt, r_sv_pk, r_cp_tk, r_bgm],
    )
    doc(
        p,
        'interactions/overview.md',
        '''- **统一键角手势路由**：角标归属随滑行/手写开关自动在「键内上/下滑放大预览」与「长按胶囊选项」间重分配，保证画出来的角标一定打得到。
- **空格超级键与底部留白**：空格集上屏、光标滑动、长按语音双锁磁吸与 1.2s 语言切换闪示于一身；底部留白支持横滑移光标与原地 1000ms 蓄力进扩选。
- **分厂商触觉与异步防卡顿音效**：独立高优线程播放 WAV（含实录紫薇轴），超时 `150ms` 自动丢弃旧音，连删掐断前声并 100ms 节流振动；精细适配三星/vivo/华为/标准线性马达。
- **无障碍**：全控件补齐语义与自定义动作、支持手柄分层焦点导航、听障离线字幕提供说话人色点与呼名振动。''',
        [r_kcr, r_slf, r_sv_fb, r_bl_ms],
    )

    # 32 design tokens
    tok_rows = [
        ('color.scheme.soft_blue.accent_light', '#42639C', 'hex', '柔和蓝（兜底主题）浅色强调色', r_pal_sbl, 'light'),
        ('color.scheme.soft_blue.accent_dark', '#B4CAFA', 'hex', '柔和蓝深色强调色', r_pal_sbd, 'dark'),
        ('color.scheme.pure_black.key_dark', '#1C1C1E', 'hex', '黑白主题深色近黑键帽', r_pal_pbk, 'dark'),
        ('color.scheme.pure_black.fn_dark', '#29292B', 'hex', '黑白主题深色功能键与回车', r_pal_pbf, 'dark'),
        ('color.scheme.lavender.accent', ['#8F73E2', '#D0BCFF'], 'hex pair', '薰衣草紫浅/深主强调色', r_pal_lav, 'all'),
        ('color.dark_container.mix', 'lerp(#30343C, accent, 0.30)', 'formula', '深色功能键中性混合比例', r_pal_mix, 'dark'),
        ('color.key.pressed_tint', 0.14, 'ratio', '非玻璃按键按下向字色靠拢比例', r_fk_pt, 'all'),
        ('color.custom_image.overlay_alpha', 0.72, 'ratio', '自选背景图默认遮罩浓度（上限 0.9）', r_cimg, 'all'),
        ('color.glass.min_contrast', 4.5, 'contrast-ratio', '玻璃材质键面文字 WCAG AA 下限', r_fk_ct, 'all'),
        ('color.glass.white_panel_opacity', 0.88, 'ratio', '白色玻璃未自定义时底色兜底厚度', r_fk_wp, 'light'),
        ('color.glass.hint_min_alpha', 0.75, 'ratio', '玻璃模式下角标最低不透明度', r_fk_ha, 'all'),
        ('material.glass.blur_default_dp', 10.0, 'dp', '玻璃模糊默认半径（合法区间 0..40 dp）', r_fgp_br, 'all'),
        ('material.glass.top_feather', {'height_dp': 16, 'steps': 6}, 'dp/count', '固定键盘顶边羽化高度与分级窗数', r_gtf_ht, 'all'),
        ('material.glass.text_halo_radii', {'core_dp': 4, 'soft_dp': 8}, 'dp', '无键帽文字双层模糊托底半径', r_gh_c, 'all'),
        ('material.liquid_lens.strongest', {'stroke_dp': 1.7, 'bevel_dp': 12, 'bend_dp': 30, 'spread': 0.16, 'saturation': 1.4}, 'optical-params', '最强档液态玻璃凸透镜光学参数', r_lgs_ln, 'all'),
        ('size.key.default_height', 44, 'dp', '基准键高 KeyHeight', r_dim_kh, 'all'),
        ('size.bubble.height_down', 50, 'dp', '按压与长按胶囊主体高度 BubbleHeightDown', r_dim_bh, 'all'),
        ('size.candidate_bar.base_height', 44.0, 'dp', '候选栏与工具栏基准高度', r_cs_bh, 'all'),
        ('size.panel.min_height', 244, 'dp', '固定与悬浮共用标准最小面板高度', r_geo_mh, 'all'),
        ('size.key.min_row_mm', 6.0, 'mm', '物理毫米尺度约束的最小单排键高', r_geo_mm, 'all'),
        ('spacing.qwerty.gap', {'x_dp': 4.5, 'y_dp': 5.5}, 'dp', '26 键手机基准视觉键缝', r_kvp_qw, 'all'),
        ('spacing.t9.gap', {'x_dp': 6.0, 'y_dp': 6.0}, 'dp', '九宫格/数字/笔画基准视觉键缝', r_kvp_t9, 'all'),
        ('radius.key.default', 8, 'dp', '默认键帽圆角（大圆 12 / 方形 5 / 直角 0）', r_kb_r, 'all'),
        ('radius.keyboard_card.corner', 16, 'dp', '固定与悬浮键盘卡片外圆角', r_fl_c, 'all'),
        ('typography.key.label_base', 18, 'sp', '键面主字符基准字号（功能图标 20 dp）', r_km_lb, 'all'),
        ('typography.candidate.default', 19, 'sp', '候选字号默认（范围 12..44 sp，栏放大阈值 22 sp）', r_set_cs, 'all'),
        ('motion.duration.scale', [0, 90, 120, 180, 200, 240, 360], 'ms', 'CyMotion 统一时长阶梯', r_cm_lex, 'all'),
        ('motion.easing.emphasized_decelerate', [0.05, 0.7, 0.1, 1.0], 'cubic-bezier', '强调减速曲线', r_cm_ed, 'all'),
        ('motion.spring.move', {'damping_ratio': 0.7, 'stiffness': 1000.0}, 'compose-spring', '长按选项跟手移动弹簧（约 5% 回弹）', r_cm_ms, 'all'),
        ('motion.spring.pop', {'damping_ratio': 0.8, 'stiffness': 800.0}, 'compose-spring', '弹出层展开弹簧（约 2% 回弹）', r_cm_ps, 'all'),
        ('motion.key_cap.hermite_ms', {'cap': 235, 'glow': 500, 'release': 180}, 'ms', '按键实测 Hermite 压弹与炫光时长', r_kg_cd, 'all'),
        ('motion.caption.tick_ms', 33, 'ms', '实时字幕声带与逐字揭示统一帧率节流（~30Hz）', r_cp_tk, 'all'),
    ]
    for name, val, unit, use, ref_item, theme in tok_rows:
        token(p, name, val, unit, use, ref_item, theme=theme, origin='original-definition')

    # 6 representative components
    component(
        p,
        'tri-state-floating-keyboard-container',
        'FloatingKeyboardContainer 三态自适应键盘容器',
        [r_fl_fn, r_fl_ol, r_fl_rb, r_sp_gp, r_fl_c],
        use='统一托管固定、悬浮、分体三种键盘形态，覆盖单手侧栏、折叠屏对称避让、四角缩放、任意角旋转、贴底回归与锁定。',
        structure='BoxWithConstraints 宿主托管固定态（含单手侧栏与平板顶边上拉脱壳把手）或悬浮态（键区+底拖动条+外扩 8dp 四角亮标+锁边描线+停靠形变预览）；分体态经 BlendMode.Clear 挖空并让出中缝触摸与模糊。',
        parameters='外圆角 16dp；单手换边 220ms；拖动条高 28dp（手机 16dp）；旋转 ±90°、吸附 4°；悬浮低于 244dp 键区 0.5..1f 等比缩放；分体最小屏宽 600dp。',
        states='固定全宽/单手、悬浮可移、拖动中、贴底停靠蓄力（400ms）、长按锁定（1000/500ms）与误拖拒抖（360ms）、四角调尺寸、旋转态。',
        api='输入 isFloatingMode/scaleFactor/offsetX/Y/rotationDegrees/dockTarget；输出 onDrag/onDragEnd/onDock/onUndock/onCornerResize/onCardPositioned。',
        behavior='拖动期间仅在 Placement 阶段读本地位移零重组；松手一次性持久化并亮起四角；旋转态按 12 条横带近似可触 Region 避免斜边碎片卡顿。',
        migration='将实时拖拽变换与持久化几何分离；旋转约束通过投影顶栏与底拖条保护点反解安全边界；分体中缝同步联动绘制、模糊分窗与触摸热区。',
        example='FloatingKeyboardContainer(isFloatingMode = true, rotationDegrees = 0f, onDock = { ... }) { KeyboardBody() }',
        avoid='旋转态（|deg|>=0.05°）主动禁用四角缩放与贴底停靠；普通不可透传触摸的页面需另配透明宿主。',
        related=[PID + '.animation.floating-lock-sweep-and-nudge', PID + '.animation.split-keyboard-join-spring'],
    )
    component(
        p,
        'key-choice-bubble-overlay',
        'SwipeBubbleOverlay 双轨按键浮标与长按胶囊',
        [r_sb_ov, r_sb_pt, r_pb_dr, r_dim_bh],
        use='在不重组键盘行、不被卡片裁切的前提下提供零延迟单键按压浮标与 Gboard 三层视觉长按胶囊选择器。',
        structure='双轨架构：普通按压由 PressBubbleDrawable 挂入 rootView.overlay 零窗口开销绘制；长按用独立不可触 Popup 叠三层（键区轻暗遮罩 + 不透明抬升胶囊 + 实心主题强调圆盘与自动反色字）。',
        parameters='主体高 50dp（自适应上限 1.5x）；单格宽 max(34dp, units*11+14)，贴边最低 22dp 并让默认项对准按键中心；普通字 16sp、选中 21sp；按压滞留 60ms、淡出 90ms。',
        states='空闲、按压浮标、抬起滞留、快淡出、长按展开、横滑选格、下滑取消（selectedIndex<0 隐藏圆盘松手不输入）。',
        api='共享 SwipeBubbleController(state, keyBounds, update)；KeyboardSwipeBubbleOverlay(controller, background, text, accent, keyboardWidth)。',
        behavior='连打瞬间打断旧滞留切新键；长按松手淡至全透明后再留 3 帧拆窗，杜绝 Android 窗口退场闪烁。',
        migration='高频单键浮标避开系统 Window 增删改走 Overlay Canvas；胶囊绘制与手指命中格共享同一几何函数；按 WCAG 亮度决定圆盘上字色。',
        example='KeyboardSwipeBubbleOverlay(controller, bg, fg, accent, keyboardWidthPx)',
        avoid='需要松手后在菜单内二次点击的模态弹窗（此组件为松手即提交的瞬时菜单）。',
        related=[PID + '.animation.choice-bubble-spring-reveal-and-highlight'],
    )
    component(
        p,
        'adaptive-candidate-bar',
        'CandidateBar 自适应候选栏与可重排工具栏',
        [r_cb_vi, r_cs_fn, r_cb_pl, r_cb_rt],
        use='键盘顶栏统一承接空闲快捷工具栏/剪贴板预览，以及输入态候选词列表、拉动展开与长按拖选改局部。',
        structure='ScaledCandidateBar 调控密度 → 左取消槽 + 中弹性区（Idle 态 ReorderableToolbar / 输入态 PullToExpandCandidates 包裹高摩擦 LazyRow）+ 右展开/收起槽。',
        parameters='基准高 44dp（大屏 1.25x，候选字 >22sp 等比撑高至最高 88dp）；工具栏最小槽 36dp、日常长按 2000ms 换位、边缘 24dp 每 30ms 滚 ±8px；双向拉动阈值默认 48dp（阻尼 0.5x）。',
        states='Idle（工具栏/自动填充/验证码）、Composing、AssociationOnly、候选页展开态、长句局部拖选态、工具栏拖动排序态。',
        api='输入 state/page/candidatePageExpanded/toolbarActions/visuals/callbacks；工具栏排序通过 onReorder 映射回全量偏好表。',
        behavior='状态切换采用 0.7→1.0 单层高位淡入（120ms）不吞连点；玻璃态自动加厚底条并叠 GlassTextHalo 达标 4.5:1。',
        migration='候选栏切态不做双层交叉淡出防吞点击；用自绘位移橡皮筋且按下暂停回弹防点偏；工具栏可见序与全量配置序分离保留多布局专有槽。',
        example='ScaledCandidateBar(scale) { CandidateBar(state, visuals = visuals, callbacks = callbacks) }',
        avoid='单行承载多段长文编辑（需切入独立覆盖面板）。',
        related=[PID + '.animation.candidate-rubberband-and-panel-curtain'],
    )
    component(
        p,
        'liquid-glass-material-keycap',
        'LiquidGlassKeycap 液态玻璃透镜与对比度自保键帽',
        [r_lg_cap, r_lgs_cl, r_mat_s, r_kb_fn, r_fk_ct],
        use='为键盘按键与面板提供原有/霓光/折面/磨砂玻璃/三档 AGSL 液态透镜表面，在复杂壁纸与透明底上恒保 4.5:1 可读。',
        structure='pointerInput（满格零死区）→ padding（键缝内缩）→ keyGlow（键缝光+压弹+粒子）→ 底层折射/脆边影 → clip+底色 → 顶层 AGSL 凸透镜或光学配方。',
        parameters='STANDARD（0.75dp 描边 / 5dp 底折射 / 色散 0.03）、STRONG（9dp 透镜 / 18dp 弯折 / 色散 0.10）、STRONGEST（12dp 透镜 / 30dp 弯折 / 色散 0.16 / 饱和 1.4）；按下高光 1.35x。',
        states='静止、按住（描边加粗 1.6x + 叠微白）、高亮、盲打隐面（跳过绘字保留读屏与手势）、禁用降透。',
        api='Modifier.liquidGlassCap(cap, radius, highlight)、Modifier.visualMaterial(style, radius, level)、frostedKeyColor(...)。',
        behavior='全进程单例编译 AGSL 着色器；低版本或无底图平滑降级为路径缓存亮边；透镜仅计算外圈 bevel，中心提前 return 保护字符锐度。',
        migration='任何透明 UI 均应按最坏纯白/纯黑底静态求解最小不透明度（legibleOver）；降透暗键须做 1/opacity 色相补偿防发灰。',
        example='Box(Modifier.keyGlow(cap = Modifier.clip(shape).background(frostedKeyColor(...)))) { KeyLabel() }',
        avoid='蜂窝六边形键（源码自动跳过圆角矩形液态高光）；无法读取背后像素的实时模糊窗只绘方向高光。',
        related=[PID + '.animation.keycap-hermite-press-glow', PID + '.animation.key-gap-light-network-pulse'],
    )
    component(
        p,
        'dual-ink-handwriting-canvas',
        'HandwritingCanvas 双墨迹压感手写板',
        [r_hw_ly, r_hw_st, r_pm_hw],
        use='支持中/英/日连写、叠写、LaTeX 公式手写与 S Pen 压感书写/橡皮擦，支持半屏与全屏透明书写层平滑切换。',
        structure='Compose Canvas 调用 renderStrokes + 左上不拦笔语言胶囊 + 右上公式/五十音开关 + 自适应 FormulaPreviewBand + 底/侧功能键。',
        parameters='手指笔宽 3.5dp（含柔肩+高光内心）；S Pen 基准 3.4dp，压感系数 0.62+0.72*p，一阶滤波 0.6*prev+0.4*curr，每段二次贝塞尔 3 细分；透明纸自动加反色护底；并排上限 12 字。',
        states='半屏书写、全屏展开过渡（240/180ms）、手指/S Pen 压感、笔侧键橡皮擦、公式预览、日语点按直出、缺模型下载引导。',
        api='HandwritingKeyboardLayout(onKeyPress, onRecognition, onPreview, language, expanded)；纯绘制 renderStrokes(...)。',
        behavior='推理在后台线程经 Mutex 串行边写边预览；收起键盘后延迟 30s 才卸载模型避免频繁冷启动；三星设备同步按笔速合成书写声。',
        migration='区分手指与压感笔两套描边策略：压感笔须先做压力低通滤波再二次贝塞尔细分消锯齿；透明底纸加细反色护底、实色底去描边。',
        example='Canvas(Modifier.fillMaxSize()) { renderStrokes(strokes, currentStroke, inkColor, transparentPaper = true) }',
        avoid='无 ONNX 推理后端的纯展示页面或矢量插画级多混色压感笔刷。',
        related=[PID + '.animation.candidate-rubberband-and-panel-curtain'],
    )
    component(
        p,
        'realtime-caption-bar-and-ribbon',
        'CallCaptionBar 实时字幕浮条与对数梅尔声带',
        [r_cp_br, r_cp_sr, r_cp_pt, r_cp_sm, r_cp_tk],
        use='面向听障与老年人群，将周围人声、手机媒体与免提通话离线转为低抖动实时字幕，并辅以说话人色点与频谱声带。',
        structure='跨应用浮条 FullBar（74% 黑底、18dp 圆角、1–2 行 LazyColumn + 行首说话人色点与静默认领）↔ 静音自动收折右下角 QuietPill 胶囊；全屏页配套 ProgressiveText（LCS 纠错逐字揭示）与 SoundRibbon 128 点对称声带。',
        parameters='横屏 70% 宽居中、竖屏满宽；五档字号 [16,20,24,32,44]sp；逐字淡入 180ms、纠错辉光 1000ms、追平窗 0.5s（7..60 字/s）；声带 ATTACK 32 / RELEASE 7 / FLOOR 0.06 / REACH 0.92；锁 33ms 帧钟。',
        states='聆听出字、静音折叠胶囊、听筒/耳机路由提示、麦克风被占提示、暂停、说话人认领、竖向拖拽持久化定位。',
        api='CallCaptionBar(controller, route, onDrag, onClose, floating)、SoundRibbon(bands, active, color)、ProgressiveText(segments, ...)。',
        behavior='静音时 SoundRibbon 挂起于 snapshotFlow 彻底零唤醒；已稳定文字合并为单 Span 避免百级 Span 重排。',
        migration='流式 ASR 字幕用 LCS 对齐二遍修正并合并已稳文本 Span 消抖动；持续频谱组件脱离 120Hz VSync 降频至数据源 30Hz 并在静音断帧。',
        example='CallCaptionBar(controller, route = route, onDrag = ::moveY, onClose = ::stop, floating = true)',
        avoid='非免提听筒或耳机通话（系统音频路由权限限制，组件自动切提示态）。',
        related=[],
    )

    # 7 representative animations
    animation(
        p,
        'keycap-hermite-press-glow',
        '按键实测 Hermite 压弹与方形粒子炫光',
        'micro-interaction',
        [r_kg_fn, r_kg_gd, r_kg_cd, r_kg_ha, r_kg_rl],
        effect='按下首帧即压弹（83ms 压至 0.667 最小、167–183ms 超调 1.052、235ms 归 1），同步生成 4 枚跟随主题邻近色的旋转方片微光粒子向外慢移 500ms 淡出。',
        trigger='PointerEventPass.Initial 旁观任意 DOWN，或滑动追亮 slideLit 切 true。',
        start={'scale': 1.0, 'elapsed_ms': 0, 'hold_alpha': 0.4},
        end={'scale': 1.0, 'min_scale': 0.667, 'peak_scale': 1.052, 'hold_alpha_after_release': 0.0},
        timing={
            'duration_ms': {'cap': 235, 'glow': 500, 'release_fade': 180},
            'delay_ms': 0,
            'easing': {'clock': 'LinearEasing + 15-frame Hermite spline', 'glow_fade': 'smoothstep r^2(3-2r)', 'particle_travel': '1-(1-t)^4', 'release_fade': None},
            'spring': None,
            'repeat': False,
        },
        properties={'cap_duration_ms': 235, 'glow_duration_ms': 500, 'hold_alpha': 0.4, 'release_ms': 180, 'particle_count': 4, 'sample_min_scale': 0.667, 'sample_peak_scale': 1.052},
        mechanism='线性 Animatable 驱动 15 点实测 Hermite 样条缩放（235ms 后停止写图层），drawWithCache 缓存径向光晕与 Screen 混合 4 枚方片，最后 drawContent() 保持文字永在顶层锐利。',
        interrupt='连打同键立即取消旧动画并 snapTo(0f) 重播；手写笔书写态自动跳过；删除键告警时隐藏炫光让位。',
        gesture='全旁观不消费触摸，兼容三星式跨键滑动追亮。',
        accessibility='基于 Compose Animatable，自动遵循系统动画时长缩放。',
        performance='不重组键帽、不改命中区；双开关关闭时零协程与 pointerInput 挂载。',
        use='软键盘字母键、九键与功能键即时按压反馈。',
        avoid='极低端无硬件加速设备或无键帽边界的纯文本条。',
    )
    animation(
        p,
        'key-gap-light-network-pulse',
        '键缝最短路光网脉冲与多态交互波纹',
        'ambient-feedback',
        [r_gl_wv, r_gl_rs, r_gl_sw, r_gl_pr, r_gl_ts, r_gl_vg],
        effect='在键帽底层专属画布仅沿键缝传播主题色光效：打字沿 GapNet Dijkstra 最短路向外扩散（200ms，删除反向收缩），空格升起 190ms、回车横扫 260ms，切页经 Handoff 接力全盘色带。',
        trigger='按键 DOWN、长按描框、空格/回车上屏、移光标、切页与语音听写音量。',
        start={'lead_nanos': 8000000, 'running': True},
        end={'active_events': 0, 'running': False, 'cursor_fade_ms': 120},
        timing={
            'duration_ms': {'press': 200, 'space_rise': 190, 'enter_sweep': 260, 'top_edge': 240, 'cursor_fade': 120, 'voice_glide': 80},
            'delay_ms': {'top_edge_space': 90, 'top_edge_enter': 130},
            'easing': {'pulse': '1-(1-p)^2', 'fade': 'hard-cut linear tail', 'wave_dp_per_ms': 2.6},
            'spring': None,
            'repeat': False,
        },
        properties={'press_ms': 200, 'tail_steps': 5, 'voice_glide_ms': 80, 'rise_ms': 190, 'sweep_ms': 260, 'wave_dp_per_ms': 2.6, 'max_pulses': 8},
        mechanism='KeyGapLightField 懒构建键格拓扑图，单 LaunchedEffect 拉取 withFrameNanos 仅递增 stamp 重绘底层；5 级硬边实色块替代逐帧 Gradient，半透明键帽套用 EvenOdd 键缝裁切防透字。',
        interrupt='超 8 脉冲 FIFO 淘汰最早项；长按移出/多指立即收框；事件全空立刻停帧钟。',
        gesture='全旁观不消费触摸，支持跨分体中缝连边。',
        accessibility='显式读 MotionDurationScale，缩放为 0 时完全不绘制、不唤醒帧钟。',
        performance='默认关闭零挂载；整像素对齐实色块，空闲态零 CPU。',
        use='规整网格键盘（26/14/9/符号/分体/玻璃）氛围与操作状态提示。',
        avoid='非横平竖直键缝的蜂窝六边形键盘（源码显式禁用）。',
    )
    animation(
        p,
        'choice-bubble-spring-reveal-and-highlight',
        '长按胶囊弹簧展开与跟手圆盘高亮',
        'overlay-transition',
        [r_sb_mt, r_cm_md, r_cm_ms, r_cm_pd, r_cm_ps, r_cm_exit, r_sb_dl],
        effect='长按压暗键区，浮标以 0.8/800 弹簧横向展开多格胶囊，横滑时强调圆盘以 0.7/1000 弹簧回弹追踪并连续插值字号字重；普通按压抬手滞留 60ms 后 90ms 快淡出。',
        trigger='长按超时展开、横滑跨越选项格或松手结束手势。',
        start={'reveal': 0.0, 'scrim_progress': 0.0},
        end={'reveal': 1.0, 'exit_alpha': 0.0, 'clear_frames': 3},
        timing={
            'duration_ms': {'press_hold': 60, 'fade_in': 120, 'fade_out': 90, 'spring_settle': None},
            'delay_ms': {'press_release_fade': 60},
            'easing': {'enter': 'LinearOutSlowInEasing', 'exit': 'FastOutLinearInEasing'},
            'spring': {'pop': {'damping_ratio': 0.8, 'stiffness': 800.0}, 'move': {'damping_ratio': 0.7, 'stiffness': 1000.0}},
            'repeat': False,
        },
        properties={'move_damping': 0.7, 'move_stiffness': 1000.0, 'pop_damping': 0.8, 'pop_stiffness': 800.0, 'exit_fast_ms': 90, 'release_delay_ms': 60},
        mechanism='单次长按会话持有 4 个 Animatable，仅在 Canvas/Drawable 绘制期读值；snapshotFlow 格号变化直接发起新 animateTo 继承当前速度；松手淡透后多留 3 帧拆窗防退场闪屏。',
        interrupt='淡出中按新键立即丢弃旧淡出瞬切新键浮标；提交只读实时手指坐标不受弹簧滞后影响。',
        gesture='全连续手势驱动，下滑移出胶囊隐藏高亮圆盘松手取消。',
        accessibility='遵循 Compose 系统动画时长缩放。',
        performance='复用静态 Path/Paint 零逐帧 GC；普通按压走 rootView.overlay 免建弹窗窗口。',
        use='重音/符号长按选择器与单键按压预览。',
        avoid='松手后仍需停留等待二次点击的持久菜单。',
    )
    animation(
        p,
        'split-keyboard-join-spring',
        '分体键盘吸合双半拉伸与合拢回弹',
        'layout-morph',
        [r_sp_an, r_sp_wd, r_sp_jn, r_sp_tr],
        effect='分体中缝拉窄过 8%（或续拖 3%）松手后，两半携松手初速度以 0.64/480 欠阻尼弹簧靠拢并逐排裁切拉伸，触碰瞬间切为整盘并产生 12% 轻压回弹。',
        trigger='分体调节中缝拖过 joinAt 阈值后松手。',
        start={'progress': 0.0, 'joined': False},
        end={'progress': 1.0, 'joined': True, 'overshoot_width_factor': 0.12},
        timing={
            'duration_ms': None,
            'delay_ms': 0,
            'easing': None,
            'spring': {'damping_ratio': 0.64, 'stiffness': 480.0, 'visibility_threshold': 0.001},
            'repeat': False,
        },
        properties={'damping_ratio': 0.64, 'stiffness': 480.0, 'overshoot_factor': 0.12, 'join_gap_fraction': 0.08, 'join_travel_fraction': 0.03},
        mechanism='起点冻结各排实测缝边，全程不拷贝位图、不重组按键，在单次 drawWithContent 内对左右两半逐排 clipRect+scale 拉伸，p>=1 触碰瞬间切换真实布局并转整卡回弹。',
        interrupt='finally 兜底确保切换真实布局收敛。',
        gesture='速度连续承接自中缝内侧拖拽手势。',
        accessibility='基于 Compose animate，缩放为 0 时直接触达 p=1 切整盘。',
        performance='复用单一渲染层，零位图复制与零逐帧重测。',
        use='大屏/折叠屏分体工具栏或双栏面板拖合为单栏。',
        avoid='左右两半结构不可对接的异构布局。',
    )
    animation(
        p,
        'floating-lock-sweep-and-nudge',
        '悬浮锁边双弧扫掠、拒拖抖动与贴底停靠',
        'gesture-feedback',
        [r_fl_lh, r_fl_uh, r_fl_qt, r_fl_sh, r_fl_dk, r_fl_hi],
        effect='长按底条 120ms 静默后强调色边框自底中点对称上扫至顶中点（锁 1000ms / 解锁 500ms）；锁定误拖时小锁 360ms 阻尼横抖 3 周期并闪边；贴底续顶 400ms 形变回归固定态。',
        trigger='底条长按锁定、锁定态误拖、贴底续顶或触碰四角亮标。',
        start={'sweep_progress': 0.0, 'shake': 0.0, 'dock_progress': 0.0},
        end={'sweep_progress': 1.0, 'shake': 0.0, 'dock_progress': 1.0},
        timing={
            'duration_ms': {'lock_hold': 1000, 'unlock_hold': 500, 'quiet': 120, 'rewind_full': 260, 'lock_fade': 240, 'shake': 360, 'dock': 400, 'corner_in': 150, 'corner_hold': 1200, 'corner_out': 450},
            'delay_ms': {'sweep_quiet': 120, 'border_flash_hold': 150, 'corner_fade': 1200},
            'easing': {'sweep_and_shake': 'LinearEasing (shake sin(6πt)*(1-t)*3dp)', 'fade_specs': None},
            'spring': None,
            'repeat': False,
        },
        properties={'lock_hold_ms': 1000, 'unlock_hold_ms': 500, 'quiet_ms': 120, 'shake_ms': 360, 'dock_ms': 400, 'corner_hold_ms': 1200},
        mechanism='全部在 drawWithCache/drawBehind 读 Animatable，用 PathMeasure 对称镜像绘双弧；贴底刻意用 withFrameMillis 实时帧计时，防止系统动画倍率扭曲手势确认时间。',
        interrupt='扫掠中移出/多指按比例原路退回；角标淡出中按住即锁满 alpha=1；贴底上提立即取消。',
        gesture='Initial 轮旁观按下，仅锁定时消费后续事件；拖动期拉满高刷。',
        accessibility='底条提供 Button 角色、锁定状态描述与长按无障碍动作；锁边画在透明层外保辨识。',
        performance='drawWithCache 缓存半边圆角 Path 与 PathMeasure，零键区重组。',
        use='可浮动、可锁定、可停靠的工具窗或画中画卡片。',
        avoid='固定不可移动的静态弹窗。',
    )
    animation(
        p,
        'space-voice-lock-and-bottom-lift-charge',
        '空格语音双锁磁吸与底栏蓄力选字',
        'gesture-feedback',
        [r_vl_fi, r_vl_fo, r_vl_sp, r_vl_lf, r_bl_ms, r_bl_sp],
        effect='长按空格以 0.62/520 弹簧浮出左右对称圆锁，滑入锁区时 0.55/700 弹簧涨大 1.12x 并向手指磁吸最多 8dp，松手闪环锁定；底栏原地按住 1000ms 加速蓄力满后 0.45 弹性鼓弹切扩选。',
        trigger='空格长按开麦与滑入锁区，或底部留白按住 1000ms。',
        start={'lock_shown': 0.0, 'charge': 0.0, 'select': 0.0},
        end={'lock_shown': 1.0, 'lock_magnet_dp': 8, 'charge': 1.0, 'select': 1.0},
        timing={
            'duration_ms': {'space_fill': 280, 'lock_close': 140, 'flash_in': 110, 'flash_out': 380, 'bottom_charge': 1000, 'bottom_retreat': 160, 'finger_glow': 120, 'spring_settle': None},
            'delay_ms': 0,
            'easing': {'space_and_flash': 'FastOutSlowInEasing', 'bottom_charge': 'FastOutLinearInEasing', 'retreat': None},
            'spring': {'lock_pop': {'damping_ratio': 0.62, 'stiffness': 520.0}, 'lock_ready': {'damping_ratio': 0.55, 'stiffness': 700.0}, 'bottom_select': {'damping_ratio': 0.45, 'stiffness': 'Spring.StiffnessMedium'}},
            'repeat': False,
        },
        properties={'lock_pop_damping': 0.62, 'lock_pop_stiffness': 520.0, 'lock_ready_damping': 0.55, 'lock_ready_stiffness': 700.0, 'flash_in_ms': 110, 'flash_out_ms': 380, 'bottom_charge_ms': 1000, 'bottom_select_damping': 0.45},
        mechanism='finger 仅在 drawBehind 读不重组；左右锁独立弹簧防换边打架；lockReady 为绘制、提示与松手三处唯一真源，杜绝视觉到位却未锁上。',
        interrupt='滑向取消区或回退平滑反向；底栏蓄力中途横滑过 touchSlop 立即取消 1000ms 计时切光标移动。',
        gesture='锁区向外延伸至键区外沿防冲过头失锁，抬手防抖保留前一刻到位态。',
        accessibility='保留完整语义标签，纯视觉覆盖不劫持焦点。',
        performance='全量 drawBehind 矢量绘制，静息态早退零开销。',
        use='按住说话录音锁、多分支长按确认与触控光标条。',
        avoid='离散点击按钮。',
    )
    animation(
        p,
        'candidate-rubberband-and-panel-curtain',
        '候选栏橡皮筋、高摩擦惯性与面板向下揭幕',
        'panel-transition',
        [r_cb_rl, r_cb_rs, r_cb_fl, r_pr_rv, r_cm_long, r_cm_lex, r_cm_ed],
        effect='候选条越界以 0.5x 阻尼跟手偏移并 150ms 回弹，甩动采 4x 高摩擦速停；覆盖面板在固定槽内做 240ms 强调减速向下揭幕与 180ms 收起，且收起同步裁切触摸区绝不挡盲打。',
        trigger='候选条尽头外拉/甩动，或打开/关闭键盘覆盖面板。',
        start={'rubber_shown': 0.0, 'panel_progress': 0.0, 'panel_alpha': 0.5, 'panel_translate_y_dp': -10},
        end={'rubber_shown': 0.0, 'panel_progress': 1.0, 'panel_alpha': 1.0, 'panel_translate_y_dp': 0},
        timing={
            'duration_ms': {'rubber_release': 150, 'panel_open': 240, 'panel_close': 180, 'fling_and_snap': None},
            'delay_ms': 0,
            'easing': {'panel_open': [0.05, 0.7, 0.1, 1.0], 'panel_close': 'FastOutSlowInEasing', 'rubber_release': None},
            'spring': {'candidate_snap': {'damping_ratio': None, 'stiffness': 'Spring.StiffnessMedium'}},
            'repeat': False,
        },
        properties={'release_ms': 150, 'pull_resistance': 0.5, 'fling_friction_multiplier': 4.0, 'panel_open_ms': 240, 'panel_close_ms': 180, 'panel_drop_dp': 10},
        mechanism='KeyboardPanelReveal 用 clipRect(bottom = h*p) + PanelCurtainShape(p) 在收起途中同步裁掉已露出下方的触摸拦截，用户刚关面板即可盲打按键；橡皮筋回弹遇新按下立刻 hold() 防点偏词。',
        interrupt='回弹按下即停、松手续弹；面板开闭中途反向由 updateTransition 从实时进度折返。',
        gesture='NestedScrollConnection + rubberBandDrag，越过阈值触发 TextHandleMove 触觉。',
        accessibility='提供展开/收回自定义无障碍动作，开闭面板同步更新手柄焦点层。',
        performance='纯 drawWithContent 裁切与 graphicsLayer 偏移，零布局重排与零 IME 窗口高度跳动。',
        use='输入法候选栏/覆盖面板与固定高度槽位内的瞬时工具抽屉。',
        avoid='需要推动下方流式内容重新排版的页面折叠面板。',
    )
    return p
