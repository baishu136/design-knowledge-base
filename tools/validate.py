"""Audit schemas' supported subset, local links, IDs, fixed-source hashes and numeric evidence.
Only reads upstream files; writes knowledge-base VALIDATION.md and validation-results.json.
"""
from pathlib import Path
from urllib.parse import unquote
import json, re, hashlib, subprocess, sys
from previews import ONLINE, SITE

ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT.parent
errors=[]; checks={}; warnings=[]
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def check(condition,message):
    if not condition:errors.append(message)
def schema_check(value,schema,where):
    if '$ref' in schema:
        return schema_check(value,load(ROOT/'schemas'/schema['$ref']),where)
    types=schema.get('type')
    def istype(t):
        return {'object':isinstance(value,dict),'array':isinstance(value,list),'string':isinstance(value,str),'integer':isinstance(value,int) and not isinstance(value,bool),'number':isinstance(value,(int,float)) and not isinstance(value,bool),'boolean':isinstance(value,bool),'null':value is None}[t]
    if types:
        ok=any(istype(t) for t in ([types] if isinstance(types,str) else types))
        check(ok,f'{where}: type {types}')
        if not ok:return
    if 'enum' in schema:check(value in schema['enum'],f'{where}: enum')
    if isinstance(value,dict):
        for k in schema.get('required',[]):check(k in value,f'{where}: missing {k}')
        for k,s in schema.get('properties',{}).items():
            if k in value:schema_check(value[k],s,where+'/'+k)
    if isinstance(value,list):
        check(len(value)>=schema.get('minItems',0),f'{where}: minItems')
        for i,v in enumerate(value):
            if 'items' in schema:schema_check(v,schema['items'],where+'/'+str(i))
    if isinstance(value,str) and 'pattern' in schema:check(re.search(schema['pattern'],value) is not None,f'{where}: pattern {schema["pattern"]}')
    if isinstance(value,(float,int)) and 'minimum' in schema:check(value>=schema['minimum'],f'{where}: minimum')

alljson=list(ROOT.rglob('*.json'))
for f in alljson:
    try:load(f)
    except Exception as e:errors.append(f'JSON parse {f}: {e}')
checks['json_files_parsed']=len(alljson)
for pattern,sch in [('projects/*/manifest.json','manifest'),('projects/*/animations/*/spec.json','animation'),('projects/*/components/*/spec.json','component'),('projects/*/design-language/tokens.json','tokens'),('projects/*/animations/*/examples/example.json','example'),('projects/*/animations/*/preview/example.json','example'),('projects/*/components/*/examples/example.json','component-example'),('CATALOG.json','catalog')]:
    for f in ROOT.glob(pattern):schema_check(load(f),load(ROOT/'schemas'/f'{sch}.schema.json'),f.relative_to(ROOT).as_posix())

catalog=load(ROOT/'CATALOG.json'); ids=[r['id'] for r in catalog['resources']]
check(len(ids)==len(set(ids)),'Duplicate catalog ID')
checks['indexed_resources']=len(ids)
indexed=set()
for r in catalog['resources']:
    for target in [r['doc_path'],r['spec_path'],*r['example_paths'],*r['documents']]:
        if target is None:continue
        check(not Path(target).is_absolute() and '\\' not in target and '..' not in Path(target).parts,'Unsafe catalog path '+target)
        check((ROOT/target).is_file(),'Missing catalog path '+target);indexed.add(target)
    for rid in r['related_resource_ids']:check(rid in ids,'Missing related ID '+rid)
    if 'runtime-verified' in r['verification']:
        check(bool(r.get('runtime_scope')), 'Missing runtime scope '+r['id'])
    if r['spec_path'] and r['resource_type'] in ['animation','component','example']:
        check(load(ROOT/r['spec_path'])['id']==r['id'],'ID differs from spec '+r['id'])
for f in ROOT.rglob('*.md'):
    # Validation report is written at the end; an existing copy is still indexed.
    check(f.relative_to(ROOT).as_posix() in indexed,'Markdown not indexed '+str(f.relative_to(ROOT)))
    body=f.read_text(encoding='utf-8')
    for target in re.findall(r'\]\(([^)]+)\)',body):
        if re.match(r'^(https?://|mailto:|#)',target):continue
        local=unquote(target.split('#')[0].strip('<>'))
        if not local:continue
        check((f.parent/local).resolve().is_file(),'Broken Markdown link '+str(f.relative_to(ROOT))+' -> '+local)

manifests={f.parent.name:load(f) for f in ROOT.glob('projects/*/manifest.json')}
def snapshot(pid,commit):
    base=manifests[pid]
    if commit==base['commit']:return WORK/base['source_snapshot']
    rev=base['motion_review']
    assert commit==rev['commit'] and rev['source_snapshot'], (pid,commit)
    return WORK/rev['source_snapshot']

cursor=load(ROOT/'skills/shouzhuo-cursor.json')
for name,digest in cursor['sha256'].items():
    check(hashlib.sha256((ROOT/'skills/shouzhuo-cursor'/name).read_bytes()).hexdigest()==digest,'Skill source drift '+name)
checks['shouzhuo_skill_files']=len(cursor['sha256'])
source_count=0;file_count=0
for pid,manifest in manifests.items():
    print(json.dumps({'auditing_project':pid},ensure_ascii=False),flush=True)
    upstream=WORK/manifest['source_snapshot']
    check(upstream.is_dir(),'Missing snapshot '+str(upstream))
    sources=load(ROOT/f'projects/{pid}/references/source-map.json')
    cache={}
    for ref in sources:
        schema_check(ref,load(ROOT/'schemas/source.schema.json'),pid+' source')
        f=snapshot(pid,ref['commit'])/ref['path']
        check(f.is_file(),'Missing upstream '+pid+'/'+ref['path'])
        if not f.exists():continue
        if f not in cache:cache[f]=f.read_bytes()
        content=cache[f]
        check(hashlib.sha256(content).hexdigest()==ref['sha256'],'Source drift '+pid+'/'+ref['path'])
        check(1<=ref['line']<=len(content.decode('utf-8-sig').splitlines()),'Source line out of bounds '+ref['path'])
        check(f'/blob/{ref["commit"]}/' in ref['url'],'Non-pinned source URL '+ref['url'])
        source_count+=1
    file_count+=len(cache)
    review=load(ROOT/f'projects/{pid}/references/motion-review.json')
    assert review['version']==manifest['motion_review']
    assert {r['id'] for r in review['animations']}=={r['id'] for r in catalog['resources'] if r['project']==pid and r['resource_type']=='animation'}
    reviewed=review['version']['source_snapshot']
    for row in review['animations']:
        spec=load(ROOT/f"projects/{pid}/animations/{row['id'].split('.')[-1]}/spec.json")
        assert spec['code']==row['code'] and {s['commit'] for s in spec['sources']}=={row['source_commit']}
        assert {s['path']:s['sha256'] for s in spec['sources']}=={s['path']:s['source_sha256'] for s in row['files']}
        for item in row['files']:
            f=(WORK/reviewed if reviewed else upstream)/item['path']
            assert (hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None)==item['review_sha256'],f
    checks[pid+'_reviewed_animations']=len(review['animations'])
    # The entire supported-text inventory is hashed, so unchanged source is independently checked.
    inventory=load(ROOT/f'projects/{pid}/references/file-inventory.json')['files']
    for item in inventory:
        f=upstream/item['path']
        check(f.is_file(),'Inventory source missing '+str(f))
        if f.exists():check(hashlib.sha256(f.read_bytes()).hexdigest()==item['sha256'],'Inventory source modified '+str(f))
    checks[pid+'_text_snapshot_files_checked']=len(inventory)
    if pid=='mihon':
        result=subprocess.run(['git','-C',str(upstream),'status','--porcelain'],capture_output=True,text=True)
        check(result.returncode==0 and not result.stdout.strip(),'Mihon worktree changed')
    check(len(list((ROOT/f'projects/{pid}/animations').glob('*/spec.json')))==manifest['coverage']['animations'],'Animation count mismatch '+pid)
    check(len(list((ROOT/f'projects/{pid}/components').glob('*/spec.json')))==manifest['coverage']['components'],'Component count mismatch '+pid)
checks['source_records_checked']=source_count;checks['unique_cited_source_files']=file_count

# Independent bindings join a source regex capture to an emitted spec parameter.
# Each animation has at least one binding. Non-explicit/delegated values stay unknown.
bindings=[
 ('mihon','adaptive-sheet','presentation-core/src/main/java/tachiyomi/presentation/core/components/AdaptiveSheet.kt',r'durationMillis = (350)','timing.duration_ms'),
 ('mihon','reader-bars','app/src/main/java/eu/kanade/presentation/reader/appbars/ReaderAppBars.kt',r'tween<IntOffset>\((200)\)','timing.duration_ms.slide'),
 ('mihon','reader-bars','app/src/main/java/eu/kanade/presentation/reader/appbars/ReaderAppBars.kt',r'tween<Float>\((150)\)','timing.duration_ms.fade'),
 ('mihon','fast-scroller','presentation-core/src/main/java/tachiyomi/presentation/core/components/VerticalFastScroller.kt',r'ThumbLength = (48)\.dp','properties.thumb_length_dp'),
 ('mihon','combined-progress','presentation-core/src/main/java/tachiyomi/presentation/core/components/CircularProgressIndicator.kt',r'tween\((2000), easing = LinearEasing\)','timing.duration_ms.rotation'),
 ('mihon','button-elevation','presentation-core/src/main/java/tachiyomi/presentation/core/util/Elevation.kt',r'durationMillis = (120)','timing.duration_ms.incoming'),
 ('cherry-studio-app','menu-panel','packages/ui/src/motion.ts',r'slow: (350)','timing.duration_ms.open'),
 ('cherry-studio-app','menu-panel','packages/ui/src/motion.ts',r'base: (250)','timing.duration_ms.close'),
 ('cherry-studio-app','menu-panel','packages/ui/src/components/menu/menu-motion.ts',r'menuRestingScale = (0\.97)','properties.scale.0'),
 ('cherry-studio-app','rotating-text','packages/ui/src/motion.ts',r'damping: (31\.5)','timing.spring.damping'),
 ('cherry-studio-app','rotating-text','packages/ui/src/components/text-animation/text-animation.tsx',r'ENTER_FADE_DELAY = (60)','timing.delay_ms.enter_fade'),
 ('cherry-studio-app','effort-slider','src/frontend/features/chat/components/ChatInput/effortSlider/utils/constants.ts',r'duration: (200)','timing.duration_ms'),
 ('cherry-studio-app','image-zoom','src/frontend/components/ArtifactPreview/components/ArtifactImageViewer/ZoomableImage.tsx',r'DOUBLE_TAP_SCALE = (2\.5)','end_state.doubleTapScale'),
 ('cherry-studio-app','native-bottom-sheet','packages/ui/src/components/bottom-sheet/bottom-sheet.tsx',r'MAX_CARD_WIDTH = (720)','properties.max_width'),
 ('cherry-studio-app','foil-loader','packages/ui/src/components/loading/image-generation-loader.tsx',r'CLOCK_WRAP_SECONDS = (1200)','properties.clock_wrap_seconds'),
 ('cherry-studio','resource-pane','src/renderer/components/chat/shell/paneLayout.ts',r'duration: (0\.3)','timing.duration_ms',1000),
 ('cherry-studio','dialog','packages/ui/src/components/primitives/dialog.tsx',r'animation-duration-\[(260)ms\]','timing.duration_ms.content_open'),
 ('cherry-studio','selector-shell','src/renderer/assets/styles/animation.css',r'animation-selector-shell-panel-enter (150)ms','timing.duration_ms.open'),
 ('cherry-studio','composer-dock','src/renderer/assets/styles/animation.css',r'animation-chat-composer-dock-down (220)ms','timing.duration_ms'),
 ('cherry-studio','smooth-scroll','src/renderer/components/chat/messages/list/useSmoothScrollAnimation.ts',r'DEFAULT_FRAMES = (50)','timing.frames'),
 ('cherry-studio','text-shimmer','src/renderer/assets/styles/animation.css',r'animation-shimmer (3)s linear','timing.duration_ms',1000),
 ('cherry-studio','heatmap-entry','src/renderer/assets/styles/animation.css',r'animation-usage-heatmap-cell-enter (520)ms','timing.duration_ms'),
 ('droiddeck','focus-glide','app/src/main/java/com/droiddeck/launcher/ui/FocusGlide.kt',r'minOf\(left, (0\.004)f\)','properties.integration_substep_ms',1000),
 ('droiddeck','focus-glide','app/src/main/java/com/droiddeck/launcher/ui/FocusGlide.kt',r'lead\(\) = Edge\(0\.62f, (700)f\)','timing.spring.lead.stiffness'),
 ('droiddeck','chip-glide','app/src/main/java/com/droiddeck/launcher/ui/SharedMotion.kt',r'delay\(Motion.ms\((40)\)','timing.delay_ms.trail'),
 ('droiddeck','launch-flood','app/src/main/java/com/droiddeck/launcher/ui/LaunchFlood.kt',r'dampingRatio = (0\.48)f','timing.spring.dampingRatio'),
 ('droiddeck','page-flood','app/src/main/java/com/droiddeck/launcher/ui/PageFlood.kt',r'PAGE_RETURN_MS = (900)','timing.duration_ms.retention'),
 ('droiddeck','button-press','app/src/main/java/com/droiddeck/launcher/ui/FrontEndWidgets.kt',r'if \(pressed\) (0\.955)f','end_state.pressed_scale'),
 ('droiddeck','lift-sheet','app/src/main/java/com/droiddeck/launcher/ui/LiftSheet.kt',r'PIECES = (12)','properties.pieces'),
 ('droiddeck','lift-sheet','app/src/main/java/com/droiddeck/launcher/ui/LiftSheet.kt',r'val flick = with\(density\) \{ (600)\.dp','properties.flick_threshold_dp_per_s'),
 ('droiddeck','inner-gamer','app/src/main/java/com/droiddeck/launcher/ui/Theme.kt',r'RGB_HUE_STEP = (3)f','properties.hue_step_degrees'),
 ('droiddeck','logo-throbber','app/src/main/java/com/droiddeck/launcher/ui/Throbber.kt',r'LOOP_MS = (1900)','timing.duration_ms'),
 ('droiddeck','session-activity','app/src/main/res/anim/session_rise.xml',r'android:duration="(380)"','timing.duration_ms.enter'),
 ('droiddeck','session-activity','app/src/main/res/anim/session_sink.xml',r'android:duration="(320)"','timing.duration_ms.exit'),
]
# Lilt has both response-based springs and non-spring paths. Bind the actual tracks.
for slug,path,pattern,pointer,*factor in [
    ('cursor-glide','ui/theme.go',r'CursorLead\s+= .*Response: ([\d.]+), Ease: true','timing.easing.lead_response_s'),
    ('cursor-glide','ui/theme.go',r'CursorTrail\s+= .*Response: ([\d.]+), Ease: true','timing.easing.trail_response_s'),
    ('cursor-press','ui/cursor.go',r'pressDepth = (\d+)','properties.press_depth'),
    ('cursor-press','ui/cursor.go',r'leanFactor = ([\d.]+)','properties.lean_factor'),
    ('cursor-press','ui/focus.go',r'leanDist = (\d+)','properties.key_lean'),
    ('hold-confirm','widget/button.go',r'progress.SetPrecision\(([\d.]+)\)','properties.precision'),
    ('busy-result','widget/control.go',r'loadingDelay = ([\d.]+)','timing.delay_ms',1000),
    ('busy-result','widget/button.go',r'resultHold = ([\d.]+)','timing.result_hold_ms',1000),
    ('busy-result','widget/control.go',r'OffsetX\(\).Kick\((-\d+)\)','properties.kick_x'),
    ('busy-result','widget/control.go',r'float64\(i\)\*([\d.]+)','properties.phase_step'),
    ('scroll-wave','widget/scroll.go',r'waveSteps = (\d+)','properties.wave_steps'),
    ('scroll-wave','widget/scroll.go',r's.stagger = ([\d.]+)','properties.stagger'),
    ('scroll-wave','widget/chip.go',r'chipStagger = ([\d.]+)','properties.chip_stagger'),
    ('drag-fling','widget/scroll.go',r'flingFactor = (\d+)','properties.fling_factor'),
    ('drag-fling','ui/input.go',r'dragSlop = (\d+)','properties.slop'),
    ('drag-fling','anim/spring.go',r'RubberBandCoefficient float32 = ([\d.]+)','properties.rubber_band'),
    ('marquee','widget/label.go',r'marqueeSpeed = (\d+)','properties.speed'),
    ('marquee','widget/label.go',r'marqueePause = (\d+)','timing.delay_ms',1000),
    ('marquee','widget/label.go',r'marqueePause = (\d+)','timing.end_pause_ms',1000),
    ('mark-fill','widget/toggle.go',r'markSize = (\d+)','properties.size'),
    ('mark-fill','widget/toggle.go',r'float32\(size\) \* ([\d.]+)','properties.fill_ratio'),
    ('chip-fill','widget/chip.go',r'chipBarH = (\d+)','properties.bar_height'),
    ('chip-fill','widget/chip.go',r'chipGrow = ([\d.]+)','properties.grow'),
    ('page-stack','ui/layers.go',r'-scrW / (\d+)','properties.parallax_divisor'),
    ('page-stack','ui/layers.go',r'backPeek = (\d+)','properties.peek'),
    ('page-stack','ui/layers.go',r'backNudge = (\d+)','properties.root_nudge'),
    ('drawer-slide','ui/layers.go',r'rad \*= (\d+)','properties.radius_multiplier'),
    ('dialog-drop','ui/layers.go',r'popupMargin = (\d+)','properties.margin'),
    ('toast-slide','widget/dialog.go',r'toastHold = (\d+)','timing.hold_ms',1000),
]:
    bindings.append(('lilt',slug,path,pattern,pointer,*factor))
# Each rule uses a specific file in the motion's pinned source tree.
from author_review import PHONE, M, DESK, D, TOKENS, RING, ICON, GESTURE, NOTES, SEARCH, UI
def bind(pid,slug,path,rows):
    for row in rows:bindings.append((pid,slug,path,*row))
bind(PHONE,'effort-slider','src/frontend/features/chat/components/ChatInput/effortSlider/utils/constants.ts',
    [(r'effortSliderMagnetRadius = (0\.5)','properties.radius_stops')])
bind(PHONE,'effort-slider','src/frontend/features/chat/components/ChatInput/effortSlider/utils/effortSliderMath.ts',
    [(r'distance < (0\.001)','properties.bypass_below_stops')])
bind(PHONE,'foil-loader','packages/ui/src/components/loading/image-generation-loader-effect.ts',[
    (r'CYCLE_SECONDS = (2\.4)','timing.duration_ms',1000),(r'normalize\(float2\(1\.0, (0\.55)','properties.axis_before_normalization.1'),
    (r'float wash = exp\(-x \* x \* (5\.0)','properties.beam_decay.0'),(r'float band = exp\(-x \* x \* (30\.0)','properties.beam_decay.1'),
    (r'float core = exp\(-x \* x \* (260\.0)','properties.beam_decay.2'),(r'presence = smoothstep\(0.0, (0\.12)','properties.phase_ramp'),
    (r'sparkle = smoothstep\((0\.985)','properties.sparkle_threshold')])
bind(PHONE,'image-zoom','src/frontend/components/ArtifactPreview/components/ArtifactImageViewer/ZoomableImage.tsx',[(r'MAX_SCALE = (4)','end_state.releaseScaleRange.1')])
bind(PHONE,'rotating-text',TOKENS,[(r'stiffness: (248)','timing.spring.stiffness')])
bind(M,'fast-scroller','presentation-core/src/main/java/tachiyomi/presentation/core/components/VerticalFastScroller.kt',[(r'\.sample\((0\.1)\.seconds','timing.sample_ms',1000)])
bind(D,'page-flood',UI+'PageFlood.kt',[(r'it.value >= (0\.995)','properties.ordinary_edges_ready'),(r'it.value >= (0\.9)f','properties.target_edges_ready'),
    (r'tile.animateTo\(0f, Motion.tw\((360), 60','timing.duration_ms.ordinary_tile_out'),(r'shown.animateTo\(1f, Motion.tw\((320)','timing.duration_ms.ordinary_content_in')])
bind(D,'launch-flood',UI+'LaunchFlood.kt',[(r'minOf\(w, h\) \* (0\.42)','properties.blob_corner_factor')])
bind(PHONE,'icon-swap',TOKENS,[
    (r'morph: \{ damping: (24),','timing.spring.damping'),
    (r'morph: .*?mass: (0\.85),','timing.spring.mass'),
    (r'morph: .*?stiffness: (320) ','timing.spring.stiffness')])
bind(PHONE,'icon-swap',ICON,[(r'scale: (0\.85)','properties.scale_base'),(r'\+ (0\.15) \* value','properties.scale_gain')])
bind(PHONE,'avatar-quota',TOKENS,[(r'slow: (350)','timing.duration_ms.morph'),(r'slow: (350)','timing.duration_ms.glint',2)])
bind(PHONE,'avatar-quota',RING,[(r'size = (44)','properties.size_default'),(r'strokeWidth = (2)','properties.stroke_width'),
    (r'center - (1\.5)','properties.radius_inset'),(r'strokeOpacity: (0\.9)','properties.glint_alpha_gain'),
    (r'circumference \* \((0\.6)','properties.glint_start'),(r'\+ (0\.56) \* glint','properties.glint_travel'),
    (r'strokeDasharray=\{\[(3),','properties.glint_length')])
bind(M,'notes-reflow',NOTES,[(r'FADE_TIME = tween<Float>\((500)','timing.duration_ms.fade')])
for name,prop in [('MIN_SCALE','properties.min_scale'),('CLOSING_DURATION_MILLIS','timing.duration_ms.commit'),
    ('CLOSING_FADE_START_MILLIS','timing.delay_ms.fade'),('CLOSING_FADE_END_MILLIS','timing.duration_ms.fade_end'),
    ('SETTLE_DURATION_MILLIS','timing.duration_ms.cancel_base'),('SCRIM_FADE_DURATION_MILLIS','timing.duration_ms.scrim'),
    ('MAX_SCRIM_ALPHA_DARK','properties.dark_scrim'),('MAX_SCRIM_ALPHA_LIGHT','properties.light_scrim')]:
    bind(M,'predictive-back',GESTURE,[(name+r' = ([\d.]+)',prop)])
bind(M,'predictive-back',GESTURE,[(r'ClosingTranslationY = (\d+)\.dp','properties.drop_dp'),(r'WindowMargin = (\d+)\.dp','properties.margin_dp'),(r'pow\((3\.4)f','properties.drop_power')])
bind(DESK,'search-reveal',SEARCH,[(r'collapsedSize = (32)','properties.default_size_px'),(r'Search size=\{(14)','properties.default_icon_px'),
    (r'width: maxWidth, transition: \{ duration: animated \? (0\.3)','timing.duration_ms.width',1000),
    (r'delay: animated \? (0\.3)','timing.delay_ms.button_return',1000),(r'duration: animated \? (0\.1)','timing.duration_ms.button',1000)])
bind(D,'step-out',UI+'StepOut.kt',[
    (r'OutPull = (\d+)\.dp','properties.pull_dp'),(r'OutBoxCorner = (\d+)\.dp','properties.box_corner_dp'),
    (r'OutFillet = (\d+)\.dp','properties.fillet_dp'),(r'rim = with\(density\) \{ (1\.4)','properties.stroke_dp'),
    (r'Motion.sp\((0\.8)f, 380f','timing.spring.damping_ratio'),(r'Motion.sp\(0\.8f, (380)f','timing.spring.stiffness'),
    (r'Motion.ms\((260) \+ i','timing.delay_ms.first'),(r'260 \+ i \* (55)','timing.delay_ms.step'),
    (r'a.animateTo\(1f, Motion.tw\((220)','timing.duration_ms.item'),(r'edge.animateTo\(rest, Motion.tw\((240)','timing.duration_ms.edge_out'),
    (r'presence.animateTo\(0f, Motion.tw\((160)','timing.duration_ms.with_page')])
bind('lilt','cursor-leap','ui/cursor.go',[(r'leapHeight = (3)','properties.bump'),(r'leapGrow\s+= (2)','properties.grow')])
for f in ROOT.glob('projects/lilt/animations/*/spec.json'):
    spec=load(f)
    slug=f.parent.name
    check(any(b[:2]==('lilt',slug) for b in bindings),'Unbound Lilt animation '+slug)
    check(spec['timing']['duration_ms'] is None,'Lilt response mislabelled as duration '+slug)
    for name in spec['timing']['spring'] or {}:
        path='ui/theme.go' if name.startswith('Cursor') else 'widget/chip.go' if name=='ChipSpring' else 'anim/spring.go'
        for field,target in [('Response','response_s'),('Damping','damping_ratio')]:
            pattern=rf'\b{re.escape(name)}\s+= [^}}\n]*?{field}: ([\d.]+)'
            bindings.append(('lilt',slug,path,pattern,'timing.spring.'+name+'.'+target))
lilt_tokens=load(ROOT/'projects/lilt/design-language/tokens.json')['tokens']
check(len({t['name'] for t in lilt_tokens})==len(lilt_tokens),'Duplicate Lilt token')
check(load(ROOT/'projects/lilt/references/acquisition.json')['commit']==manifests['lilt']['commit'],'Lilt acquisition differs')
switch='smooth-option-switcher'
css='skills/'+switch+'/references/styles.css'
for slug,pattern,pointer,scale in [
    ('primary-glide',r'(?s)\.slider \{.*?width: (50)%','properties.width_content_pct',1),
    ('primary-glide',r'\.slider \{ transform: translateX\((100)%','end_state.translate_x_self_pct',1),
    ('primary-glide',r'(?s)\.slider \{.*?transition: (0\.5)s','timing.duration_ms.slider',1000),
    ('primary-glide',r'(?s)\.free-wrapper \{.*?transition: (0\.1)s','timing.duration_ms.free_text',1000),
    ('submenu-expand',r'(?s)\.premium \{.*?transition: (0\.3)s','timing.duration_ms.title',1000),
    ('submenu-expand',r'(?s)\.version-menu \{.*?transition: (0\.5)s','timing.duration_ms.menu',1000),
    ('submenu-expand',r'(?s)\.version-menu \{.*?z-index: (150);','properties.menu_z',1),
    ('submenu-expand',r'(?s)\.premium \{.*?z-index: (200);','start_state.title_z',1),
    ('submenu-expand',r'translateY\((10)px\)','end_state.title_y_px',1),
    ('submenu-expand',r'gap: (8)px;','start_state.gap_px',1),
    ('submenu-expand',r'scale\((0\.6)\)','start_state.menu_scale',1),
    ('billing-glide',r'(?s)\.menu-slider \{.*?transition: (0\.5)s','timing.duration_ms.left',1000),
    ('billing-glide',r'(?s)\.menu-slider \{.*?width: (48)%','properties.width_pct',1),
    ('billing-glide',r'(?s)\.menu-slider \{.*?left: (2)%','start_state.left_pct',1),
    ('billing-glide',r'\.menu-slider \{ left: (50)%','end_state.left_pct',1),
    ('billing-glide',r'(?s)#monthly:checked.*?transition: (0\.5)s','timing.duration_ms.selected_text',1000),
]:
    bindings.append((switch,slug,css,pattern,pointer,scale))
evidence=[]
for binding in bindings:
    pid,slug,path,pattern,pointer,*factor=binding
    owner=load(ROOT/f'projects/{pid}/animations/{slug}/spec.json')['sources'][0]['commit']
    source=(snapshot(pid,owner)/path).read_text(encoding='utf-8-sig')
    match=re.search(pattern,source)
    check(match is not None,'Missing numeric evidence '+pid+'/'+slug+': '+pattern)
    if not match:continue
    actual=load(ROOT/f'projects/{pid}/animations/{slug}/spec.json')
    for k in pointer.split('.'):actual=actual[int(k)] if isinstance(actual,list) else actual[k]
    expected=float(match.group(1))*(factor[0] if factor else 1)
    check(actual==expected,'Parameter differs '+pid+'/'+slug+'/'+pointer)
    evidence.append(dict(project=pid,animation=slug,source_commit=owner,source_path=path,line=source[:match.start(1)].count('\n')+1,pattern=pattern,spec_pointer=pointer,value=actual))
# Check delegated values were not filled with guessed numbers.
for pid,slug in [('mihon','shared-axis-navigation'),('cherry-studio-app','image-zoom'),('cherry-studio-app','native-bottom-sheet'),('cherry-studio','smooth-scroll')]:
    spec=load(ROOT/f'projects/{pid}/animations/{slug}/spec.json')
    check(spec['timing']['duration_ms'] is None,'Guessed duration '+pid+'/'+slug)
    if slug=='shared-axis-navigation':
        content=(WORK/manifests[pid]['source_snapshot']/'app/src/main/java/eu/kanade/presentation/util/Navigator.kt').read_text(encoding='utf-8-sig')
        check('materialSharedAxisX(' in content and 'rememberSlideDistance()' in content,'Shared-axis delegated source changed')
        evidence.append(dict(project=pid,animation=slug,delegated=True,source_path='app/src/main/java/eu/kanade/presentation/util/Navigator.kt',duration=None))
checks['parameter_evidence_bindings']=len(evidence)

runtime=subprocess.run(['node',str(ROOT/'tools/check-examples.mjs')],capture_output=True,text=True)
check(runtime.returncode==0,'Example harness failed: '+runtime.stderr)
checks['example_harness']=json.loads(runtime.stdout) if runtime.returncode==0 else runtime.stdout
droid_runtime=subprocess.run(['node',str(ROOT/'tools/check-droiddeck.mjs')],capture_output=True,text=True)
check(droid_runtime.returncode==0,'DroidDeck example harness failed: '+droid_runtime.stderr)
checks['droiddeck_example_harness']=json.loads(droid_runtime.stdout) if droid_runtime.returncode==0 else droid_runtime.stdout
skill_runtime=subprocess.run([sys.executable,'-X','utf8',str(ROOT/'tools/check-skill.py')],capture_output=True,text=True,encoding='utf-8')
check(skill_runtime.returncode==0,'Skill behavior checks failed: '+skill_runtime.stderr)
checks['skill_behavior']=json.loads(skill_runtime.stdout) if skill_runtime.returncode==0 else skill_runtime.stdout
# Check recorded Chromium evidence against the exact inputs. Never start a browser or execute
# third-party tests in this offline audit. The capture is opt-in via check-switcher.cjs.
web_root=ROOT/'projects'/switch
probe=load(web_root/'references/browser-probe.json')
upstream=WORK/manifests[switch]['source_snapshot']
example_dir=web_root/'animations/primary-glide/examples'
check(probe['commit']==manifests[switch]['commit'],'Browser capture commit mismatch')
def verify_digest(path,expected):
    check(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==expected,'Stale browser evidence: '+path.name)
check(set(probe['input_sha256'])=={'styles.css','production.css','example.html','accessible.html'},'Unexpected browser inputs')
for name,digest in probe['input_sha256'].items():
    verify_digest((upstream/css).parent/name,digest)
verify_digest(ROOT/'tools/check-switcher.cjs',probe['probe_sha256'])
verify_digest(example_dir/'switcher.html',probe['example_sha256'])
observed=probe['observations']
verify_digest(example_dir/'annual.png',observed['reimplementation']['screenshot_sha256'])
check(observed['collapse']['at_25ms']==['free','monthly'],'Recheck the documented early-hit observation')
check(observed['canonical']['normal_reopen']==['premium','annual'],'Recheck stable reopening')
check(observed['accessible']['midflight_reduce'] and observed['accessible']['keyboard'],'Keyboard/reduced motion observation missing')
check(observed['reimplementation']['early_reopen']==['plus','year'],'Example did not preserve annual choice')
acquisition=load(web_root/'references/acquisition.json')
for name,digest in acquisition['binary_sha256'].items():
    verify_digest(upstream/name,digest)
check(acquisition['commit']==probe['commit'],'Acquisition and runtime evidence differ')
checks['web_recorded_evidence']=dict(browser=probe['chromium'],mode='saved capture, hashes verified; no browser rerun',known_issue='rapid switch hit testing',example_round_trips=observed['reimplementation']['rapid_round_trips'])
warnings.append('Upstream rapid round-trip assertion failed once in three runs. See projects/smooth-option-switcher/references/browser-checks.md.')
for kind in ['components','animations']:
    for f in ROOT.glob('projects/*/'+kind+'/*/spec.json'):
        spec=load(f)
        check(spec['runtime_verified']==(spec['project']==switch),'Unexpected runtime claim '+str(f))
        if spec['runtime_verified']:
            check(bool(spec['runtime_scope']) and ROOT/spec['runtime_evidence']==web_root/'references/browser-probe.json','Missing evidence '+str(f))
            if kind=='animations':
                curves=re.findall(r'cubic-bezier[(]([0-9., ]+)[)]',(upstream/css).read_text(encoding='utf8'))
                check(bool(curves) and all([float(v) for v in c.split(',')]==spec['timing']['easing']['parameters'] for c in curves),'Easing mismatch '+str(f))
for f in ROOT.glob('projects/*/animations/*/examples/example.json'):
    ex=load(f);check(ex['visual_runtime_verified']==(f.parent==example_dir),'Unexpected visual runtime claim '+str(f))
    for name in ex['files']:check((f.parent/name).is_file(),'Missing example file '+name)

# Match every stable numeric alias to its real, project-local interactive file.
registry=load(ROOT/'previews/codes.json')
preview=load(ROOT/'previews/index.json')['entries']
captures=load(ROOT/'preview-validation.json')
for path,field in [('tools/check-previews.cjs','probe_sha256'),('previews/index.html','guide_sha256'),('previews/index.json','index_sha256')]:
    verify_digest(ROOT/path,captures[field])
lookup={r['id']:r for r in catalog['resources']}
coded={k for k,r in lookup.items() if r['resource_type'] in ('animation','component')}
check(coded==set(registry)==set(captures['checks'])=={e['id'] for e in preview},'Missing or stale numeric alias')
check(len(coded)==len(set(registry.values()))==len(preview),'Duplicate resource or numeric alias')
guide=(ROOT/'previews/README.md').read_text(encoding='utf8')
home=(ROOT/'README.md').read_text(encoding='utf8')
check('| 项目 | 预览 | 分析版本 |' in home,'Missing project preview column')
clips=load(ROOT/'previews/recordings.json')['clips']
check(set(clips)=={e['code'] for e in preview if e['type']=='animation'},'Missing or stale GIFs')
check(captures.get('pages_routes',{}).get('codes')==len(preview),'Missing Pages routing checks')
check((ROOT/'.nojekyll').is_file() and 'previews/index.html' in (ROOT/'index.html').read_text(encoding='utf8'),'Missing static site entry point')
check(SITE in home,'Missing live site')
for pid in manifests:
    check(f'[预览](previews/{pid}/README.md)' in home and f']({pid}/README.md)' in guide,'Missing project preview '+pid)
for row in preview:
    key=row['id'];r=lookup[key];spec=load(ROOT/r['spec_path'])
    code=registry[key];path=row['path'];pid=r['project']
    label=spec['name']+'（'+code+'）'
    check(code==row['code']==spec['code']==r['code'] and re.fullmatch('[1-9][0-9]{3}',code),'Wrong preview code '+key)
    check(label==row['name']==r['name']==spec['display_name'],'Preview label differs '+key)
    check(row['project']==pid and row['doc']==r['doc_path'] and row['type']==r['resource_type'],'Preview owner differs '+key)
    check(path==r['preview_path']==spec['preview_path'] and path in r['example_paths'] and path in spec['example_paths'],'Missing preview link '+key)
    check(path.startswith('projects/'+pid+'/') and path.endswith('.html'),'Cross-project preview '+key)
    md=(ROOT/'previews'/pid/'README.md').read_text(encoding='utf8')
    article=(ROOT/r['doc_path']).read_text(encoding='utf8')
    url=ONLINE+code
    check(r.get('preview_url')==url and f'[{label}]({url})' in md and f'[文件](../../{path})' in md and label in article and url in article,'Missing numbered link '+key)
    if row['type']=='animation':
        check(r['source_commit']==spec['sources'][0]['commit'],'Wrong motion commit '+key)
        clip=clips[code]
        gif=clip['path']
        check(gif==f'previews/{pid}/{code}.gif' and gif==r['recording_path'] and gif in r['documents'],'GIF missing from catalog '+key)
        check(clip['id']==key and clip['demo']==path and clip['frames']>=3,'Wrong clip source '+key)
        verify_digest(ROOT/path,clip['source_sha256'])
        verify_digest(ROOT/gif,clip['sha256'])
        verify_digest(ROOT/'tools/record-motion.cjs',clip['recorder_sha256'])
        check(f']({code}.gif)]({url})' in md and f'](../../../../{gif})]({url})' in article,'Missing embedded capture '+key)
        check((ROOT/gif).read_bytes()[:6] in (b'GIF89a',b'GIF87a'),'Bad GIF '+key)
    test=captures['checks'][key]
    check(test['code']==code and test['path']==path and test['passed'] and test['scope'],'Missing browser observation '+key)
    verify_digest(ROOT/path,test['sha256'])
    if '/preview/' in path:
        ex=load((ROOT/path).with_name('example.json'))
        check(ex['animation_id']==key and ex['sources']==spec['sources'] and ex['upstream_commit']==spec['sources'][0]['commit'],'Wrong motion study source '+key)
        check(ex['id'] in r['related_resource_ids'] and ex['visual_runtime_verified'] and ex['runtime_scope'],'Missing motion study verification '+key)
checks['numbered_previews']=dict(projects=len(manifests),animated_gifs=len(clips),pages_routes=captures['pages_routes'],codes=len(registry),unique_html_files=len({r['path'] for r in preview}),
    dedicated_animation_pages=sum('/preview/' in r['path'] for r in preview),scope='local index, paths, aliases, SHA-256 and recorded Chromium interaction checks')

# Every component must lead to an offline HTML example and a recorded scenario.
component_report=load(ROOT/'component-validation.json')
verify_digest(ROOT/'tools/check-components.cjs',component_report['probe_sha256'])
verify_digest(ROOT/'demos.html',component_report['gallery_sha256'])
gallery=(ROOT/'demos.html').read_text(encoding='utf-8')
lookup={r['id']:r for r in catalog['resources']}
records=component_report['components']
component_ids=set()
pages=set()
for path in ROOT.glob('projects/*/components/*/spec.json'):
    spec=load(path)
    cid=spec['id']
    component_ids.add(cid)
    record=records.get(cid,{})
    choices=[v for v in spec.get('example_paths',[]) if v.endswith('.html')]
    check(bool(choices),'Component without HTML '+cid)
    if not choices:continue
    html=choices[0]
    pages.add(html)
    check(html.startswith('projects/'+spec['project']+'/') and '..' not in Path(html).parts,'Invalid demo path '+cid)
    check(html in lookup.get(cid,{}).get('example_paths',[]),'Unindexed HTML '+cid)
    check(cid in gallery and html in gallery,'Missing from gallery '+cid)
    check(html in indexed and '打开 HTML 演示' in path.with_name('README.md').read_text(encoding='utf8'),'Missing HTML navigation '+cid)
    check(record.get('passed') is True and record.get('scope') and record.get('path')==html,'Missing scenario '+cid)
    page=ROOT/html
    verify_digest(page,record.get('sha256'))
    if not page.is_file():continue
    check(not re.search(r'<(?:script|img|link|iframe)\b[^>]*?(?:src|href)\s*=\s*["\x27](?:https?:)?//',page.read_text(encoding='utf8'),re.I),'External demo dependency '+cid)
    metadata=page.with_name('example.json')
    check(metadata.is_file(),'Missing metadata '+cid)
    if not metadata.is_file():continue
    example=load(metadata)
    check(example['entry_file']==page.name and example['project']==spec['project'],'Wrong example scope '+cid)
    check(example['upstream_commit']==manifests[spec['project']]['commit'],'Stale demo source '+cid)
    check(example['id'] in spec['related_resources'] and html in lookup.get(example['id'],{}).get('example_paths',[]),'Missing linked example '+cid)
    check(example['visual_runtime_verified'] and example['runtime_scope'] and 'runtime-verified' in example['verification'],'Unverified demo '+cid)
    if 'component_id' in example:
        check(example['component_id']==cid and example['sources']==spec['sources'],'Component demo source mismatch '+cid)
check(component_ids==set(records),'Stale component tests')
check(component_ids=={r['id'] for r in catalog['resources'] if r['resource_type']=='component'},'Component index differs from files')
checks['html_demos']=dict(components=len(component_ids),unique_files=len(pages),browser=component_report['browser'],evidence='verified saved scenario and file hashes')
result=dict(date=catalog['generated_on'],status='passed' if not errors else 'failed',checks=checks,errors=errors,warnings=warnings,parameter_evidence=evidence,limits=['HTML component studies and switcher references tested in Chromium. No full app runtime','Rapid upstream switching unreliable','Native examples not compiled','JSON Schema supported-keyword subset only','Static performance analysis only'])
(ROOT/'validation-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
report='# 最终审计与验证\n\n状态：'+result['status']+'。\n\n'+ '\n'.join(f'- {k}：`{json.dumps(v,ensure_ascii=False)}`' for k,v in checks.items())
report+='\n\n## 审计边界\n\nJSON可解析、声明Schema子集、ID唯一、关联ID、索引路径、Markdown链接、来源Commit/行范围/SHA256、全部支持文本文件快照哈希、Mihon干净工作树、组件/动画数量、参数证据绑定与未知值防猜测均被检查。源码参数证据记录于validation-results.json。\n\n前四个应用与 Lilt 上游均未运行，Lilt 的独立 Go 示例未编译。Node 运行 3 个移植内核（scroll controller、loader clock、DroidDeck单边spring），模拟多刷新步长不是实际设备FPS测试。未进行原生编译、GPU 或 FPS 测量。对性能和设计意图的解释是静态分析，不是实测或官方承诺。\n\n## 浏览器专项与已知失败\n\n[预览清单](previews/README.md)同时覆盖组件与动画。[预览实测](preview-validation.json)记录按代号检索、逐个入口和独立动画操作。共用页面按各控件测试范围解释，不代表每条原生轨道均已实测。\n\n[组件 HTML 演示总览](demos.html)覆盖所有组件。逐项操作、窄屏、减少动态和文件哈希见[实测记录](component-validation.json)。这里只验证已保存的记录、关联及文件哈希，不执行原生应用。\n\nSmooth Option Switcher 两份参考页和独立示例经无头 Chromium 单独运行。本审计只核对留档哈希和观测值。上游快速往返断言三次有一次失败，收起期间存在点击旧标签的风险。[证据与复现](projects/smooth-option-switcher/references/browser-checks.md)。审计通过不代表该问题消失。原生和 React 框架片段仍未编译。\n'
if errors:report+='\n## 失败\n\n'+'\n'.join('- '+e for e in errors)
(ROOT/'VALIDATION.md').write_text(report,encoding='utf-8')
print(json.dumps({'status':result['status'],'checks':checks,'errors':errors[:30]},ensure_ascii=False))
sys.exit(1 if errors else 0)
