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
# Bindings for Uiverse Galaxy, UI Moments, Ghost Downloader 3, and CyIME (all 28 animations).
for pid,slug,path,rows in [
    ('uiverse-galaxy','pushable-depth-press','Buttons/cssbuttons-io_evil-monkey-41.html',[
        (r'transition: transform\s+(600)ms','timing.duration_ms.release'),
        (r'transition: transform\s+(250)ms','timing.duration_ms.hover'),
        (r'transition: transform (34)ms;','timing.duration_ms.press')]),
    ('uiverse-galaxy','bubble-toggle-overshoot','Toggle-switches/Galahhad_modern-quail-75.html',[
        (r'--switch-width:\s*(46)px;','properties.switch_width_px'),
        (r'--switch-height:\s*(24)px;','properties.switch_height_px'),
        (r'--circle-diameter:\s*(18)px;','properties.circle_diameter_px'),
        (r'--switch-transition: all (\.2)s','timing.duration_ms.switch',1000)]),
    ('uiverse-galaxy','wave-label-underline-reveal','Inputs/AbanoubMagdy1_afraid-yak-99.html',[
        (r'calc\(var\(--index\) \* (\.05)s\)','timing.delay_ms.char_step',1000),
        (r'transition:\s*(0\.2)s ease all;','timing.duration_ms.bar',1000),
        (r'translateY\((-20)px\)','end_state.label_translate_y_px')]),
    ('uiverse-galaxy','card-3d-y-flip','Cards/joe-watson-sbf_little-goat-24.html',[
        (r'perspective:\s*(1000)px;','properties.perspective_px'),
        (r'transition: transform (0\.8)s;','timing.duration_ms',1000),
        (r'rotateY\((180)deg\)','end_state.rotate_y_deg')]),
    ('uiverse-galaxy','checkbox-stroke-ripple','Checkboxes/Shoh2008_perfect-mouse-3.html',[
        (r'--t-base:\s*(0\.4)s;','timing.duration_ms.stroke_check',1000),
        (r'--t-fast:\s*(0\.2)s;','timing.duration_ms.stroke_uncheck',1000)]),
    ('uiverse-galaxy','tooltip-elastic-popup','Tooltips/elijahgummer_slimy-bobcat-84.html',[
        (r'transition: all (0\.3)s cubic-bezier\(0\.68','timing.duration_ms',1000),
        (r'cubic-bezier\((0\.68), -0\.55, 0\.27, 1\.55\)','timing.easing.parameters.0')]),
    ('uiverse-galaxy','dual-block-chase-loader','loaders/satyamchaudharydev_afraid-horse-51.html',[
        (r'--size:\s*(30)px;','properties.block_size_px'),
        (r'animation: up (2\.4)s cubic-bezier','timing.duration_ms',1000)]),
    ('ui-moments','ink-bleed-switch','gallery/originals/index.html',[
        (r'transition: translate (\.52)s var\(--spring\);','timing.duration_ms.knob_translate',1000)]),
    ('ui-moments','detent-spring-dial','gallery/originals/index.html',[
        (r'sweep = (135),','properties.sweep_deg'),
        (r'\(pointerTurn - detent\) \* (\.32)','properties.detent_compliance')]),
    ('ui-moments','detent-spring-dial','gallery/originals/interaction.mjs',[
        (r'time >= (\.48)\)','timing.spring.cutoff_s'),
        (r'Math\.exp\(-(15) \* time\)','timing.spring.decay_rate'),
        (r'Math\.cos\((13) \* time\)','timing.spring.damped_freq_rad_s')]),
    ('ui-moments','hold-tremble-confirm','gallery/originals/index.html',[
        (r'const duration = (1100);','timing.duration_ms.hold_fill'),
        (r'duration: (110), iterations: Infinity, delay: duration \* \.55','timing.duration_ms.tremble_cycle'),
        (r'delay: duration \* (\.55)','timing.delay_ms.tremble_ratio'),
        (r'\.hold\[data-done\] \{ width: (50)px;','properties.button_width_done_px')]),
    ('ui-moments','odometer-digit-roll','gallery/originals/index.html',[
        (r"duration: (420), easing: 'cubic-bezier\(\.25,1\.35,\.45,1\)'",'timing.duration_ms.digit_roll'),
        (r'Math\.max\((45), interval \* \.86\)','timing.repeat.hold_min_interval_ms'),
        (r'interval \* (\.86)','timing.repeat.hold_decay_factor'),
        (r'setTimeout\(tick, (420)\)','timing.delay_ms.hold_repeat_start')]),
    ('ui-moments','jelly-directional-stretch','gallery/originals/visual.html',[
        (r'Math\.min\((\.18), Math\.hypot\(x, y\) / 280\)','properties.stretch_max'),
        (r'Math\.hypot\(x, y\) / (280)','properties.stretch_divisor_px'),
        (r'rubberBand\([^,]+, -limit, limit, (18)\)','properties.rubber_band_limit_px'),
        (r'vx / scale \* (\.35)','properties.release_velocity_scale')]),
    ('ui-moments','swipe-velocity-confirm','gallery/originals/gestures.html',[
        (r'width: (220)px; height: 52px;','properties.track_width_px'),
        (r'x >= max\(\) \* (\.88)','properties.commit_position_ratio'),
        (r'velocity > (450)','properties.commit_flick_velocity_px_s'),
        (r"duration: (260), easing: 'cubic-bezier\(\.2,\.9,\.34,1\.16\)'",'timing.duration_ms.completion_bounce')]),
    ('ui-moments','like-burst-feedback','gallery/originals/actions.html',[
        (r'const roll = \{ duration: (380),','timing.duration_ms.count_roll'),
        (r'duration: (560), delay: 60,','timing.duration_ms.sparks'),
        (r'duration: 560, delay: (60),','timing.delay_ms.sparks'),
        (r'width: (54)px; height: 54px;','properties.button_size_px')]),
    ('ui-moments','paper-fold-loader','gallery/loaders/originals.mjs',[
        (r"defaults: \{size: (86), color: '#a44333', speed: 2\.4\}",'properties.default_size_px'),
        (r"defaults: \{size: 86, color: '#a44333', speed: (2\.4)\}",'timing.duration_ms',1000),
        (r'calc\(var\(--period\) \* (-\.13)\)','properties.front_delay_ratio')]),
    ('ghost-downloader-3','popup-slide-stack','app/platform/desktop_notification.py',[
        (r'WIDTH = (364)','properties.width_px'),
        (r'SCREEN_MARGIN = (12)','properties.screen_margin_px'),
        (r'SPACING = (8)','properties.stack_spacing_px'),
        (r'ENTER_DURATION, EXIT_DURATION, MOVE_DURATION = (333), 167, 250','timing.duration_ms.enter'),
        (r'ENTER_DURATION, EXIT_DURATION, MOVE_DURATION = 333, (167), 250','timing.duration_ms.exit'),
        (r'ENTER_DURATION, EXIT_DURATION, MOVE_DURATION = 333, 167, (250)','timing.duration_ms.move')]),
    ('ghost-downloader-3','segmented-progress-easing','features/http_pack/cards.py',[
        (r'FILL_EASING = (0\.25)','properties.fill_easing'),
        (r'setInterval\((16)\)','properties.timer_interval_ms')]),
    ('ghost-downloader-3','install-button-spinner','app/view/components/install_button.py',[
        (r'RING_SIZE = (16)','properties.ring_size_px'),
        (r'STOP_SIZE = (6)','properties.stop_size_px'),
        (r'_spinAni\.setDuration\((2000)\)','timing.duration_ms'),
        (r'setOpacity\((0\.3628)\)','properties.disabled_opacity'),
        (r'setOpacity\((0\.786)\)','properties.pressed_opacity')]),
    ('ghost-downloader-3','setting-group-collapse','app/view/components/setting_card_group.py',[
        (r'_collapseAnim\.setDuration\((200)\)','timing.duration_ms.height'),
        (r'setAngle\(0 if self\._collapsed else (180)\)','properties.expanded_chevron_deg')]),
    ('ghost-downloader-3','editable-label-underline','app/view/components/labels.py',[
        (r'_underlineAnim\.setDuration\((150)\)','timing.duration_ms'),
        (r'fm\.ascent\(\) \+ (2)','properties.baseline_offset_px')]),
    ('ghost-downloader-3','progress-toast-fill','app/view/components/progress_toast.py',[
        (r'BAR_HEIGHT = (3)','properties.bar_height_px'),
        (r'CORNER_RADIUS = (6)','properties.corner_radius_px'),
        (r'FILL_EASING = (0\.25)','properties.fill_easing'),
        (r'abs\(diff\) < (0\.5):','properties.snap_threshold_pct')]),
    ('cyime','keycap-hermite-press-glow','app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGlow.kt',[
        (r'KEY_GLOW_DURATION_MS = (500)','timing.duration_ms.glow'),
        (r'KEY_CAP_DURATION_MS = (235)','timing.duration_ms.cap'),
        (r'KEY_GLOW_HOLD_ALPHA = (0\.4)f','properties.hold_alpha'),
        (r'KEY_GLOW_RELEASE_MS = (180)','timing.duration_ms.release_fade')]),
    ('cyime','key-gap-light-network-pulse','app/src/main/java/com/kingzcheung/xime/ui/keyboard/GapLightNet.kt',[
        (r'GAP_LIGHT_PRESS_MS = (200)','timing.duration_ms.press'),
        (r'GAP_LIGHT_VOICE_GLIDE_MS = (80)L','timing.duration_ms.voice_glide')]),
    ('cyime','key-gap-light-network-pulse','app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyGapLight.kt',[
        (r'GAP_LIGHT_WAVE_DP_PER_MS = (2\.6)f','properties.wave_dp_per_ms'),
        (r'GAP_LIGHT_RISE_MS = (190)','timing.duration_ms.space_rise'),
        (r'GAP_LIGHT_SWEEP_MS = (260)','timing.duration_ms.enter_sweep')]),
    ('cyime','choice-bubble-spring-reveal-and-highlight','app/src/main/java/com/kingzcheung/xime/ui/theme/CyMotion.kt',[
        (r'MOVE_DAMPING = (0\.7)f','timing.spring.move.damping_ratio'),
        (r'MOVE_STIFFNESS = (1000)f','timing.spring.move.stiffness'),
        (r'POP_DAMPING = (0\.8)f','timing.spring.pop.damping_ratio'),
        (r'POP_STIFFNESS = (800)f','timing.spring.pop.stiffness')]),
    ('cyime','split-keyboard-join-spring','app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitJoinMotion.kt',[
        (r'spring\(dampingRatio = (0\.64)f, stiffness = 480f','timing.spring.damping_ratio'),
        (r'spring\(dampingRatio = 0\.64f, stiffness = (480)f','timing.spring.stiffness'),
        (r'\(1f - progress\) \* (0\.12)f','properties.overshoot_factor')]),
    ('cyime','split-keyboard-join-spring','app/src/main/java/com/kingzcheung/xime/ui/keyboard/SplitKeyboardGeometry.kt',[
        (r'JOIN_GAP_FRACTION = (0\.08)f','properties.join_gap_fraction'),
        (r'JOIN_TRAVEL_FRACTION = (0\.03)f','properties.join_travel_fraction')]),
    ('cyime','floating-lock-sweep-and-nudge','app/src/main/java/com/kingzcheung/xime/ui/keyboard/FloatingLockHandle.kt',[
        (r'FLOATING_LOCK_HOLD_MS = (1000)','timing.duration_ms.lock_hold'),
        (r'FLOATING_UNLOCK_HOLD_MS = (500)','timing.duration_ms.unlock_hold'),
        (r'FLOATING_HOLD_QUIET_MS = (120)','timing.duration_ms.quiet'),
        (r'FLOATING_LOCK_SHAKE_MS = (360)','timing.duration_ms.shake')]),
    ('cyime','space-voice-lock-and-bottom-lift-charge','app/src/main/java/com/kingzcheung/xime/ui/keyboard/SpaceVoiceLock.kt',[
        (r'SPACE_VOICE_LOCK_FLASH_IN_MS = (110)','timing.duration_ms.flash_in'),
        (r'SPACE_VOICE_LOCK_FLASH_OUT_MS = (380)','timing.duration_ms.flash_out'),
        (r'spring\(dampingRatio = (0\.62)f, stiffness = 520f\)','timing.spring.lock_pop.damping_ratio'),
        (r'spring\(dampingRatio = 0\.62f, stiffness = (520)f\)','timing.spring.lock_pop.stiffness'),
        (r'spring\(dampingRatio = (0\.55)f, stiffness = 700f\)','timing.spring.lock_ready.damping_ratio'),
        (r'spring\(dampingRatio = 0\.55f, stiffness = (700)f\)','timing.spring.lock_ready.stiffness')]),
    ('cyime','candidate-rubberband-and-panel-curtain','app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidatePullGestures.kt',[
        (r'RELEASE_MS = (150)','timing.duration_ms.rubber_release'),
        (r'PULL_RESISTANCE = (0\.5)f','properties.pull_resistance')]),
    ('cyime','candidate-rubberband-and-panel-curtain','app/src/main/java/com/kingzcheung/xime/ui/keyboard/CandidateFling.kt',[
        (r'CANDIDATE_FLING_FRICTION = (4)f','properties.fling_friction_multiplier')]),
    ('cyime','candidate-rubberband-and-panel-curtain','app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyboardPanelReveal.kt',[
        (r'\(1f - p\) \* (10)\.dp\.toPx\(\)','properties.panel_drop_dp')]),
    ('token-monitor','numeric-glyph-roll','src/electron/tokenNumberAnimation.js',[
        (r'const glyphDuration = (650);','timing.duration_ms.glyph'),
        (r'const layoutDuration = (250);','timing.duration_ms.layout'),
        (r'const wave = (150);','timing.duration_ms.live_wave'),
        (r'const periodPace = (32);','properties.period_pace_ms_per_em'),
        (r'const periodWave = (250);','timing.duration_ms.period_wave_cap'),
        (r'const retargetLayers = (2);','properties.retarget_layers'),
        (r'const retargetFloor = (0\.25);','properties.retarget_floor'),
        (r'response\(seconds, (0\.55), 0\.353\)','timing.spring.position_damping'),
        (r'response\(seconds, 0\.55, (0\.353)\)','timing.spring.position_period_s')]),
    ('token-monitor','notch-spring-morph','src/electron/notch/controller.js',[
        (r'open: \{ response: (0\.45), damping: 0\.62 \}','timing.spring.open.response'),
        (r'open: \{ response: 0\.45, damping: (0\.62) \}','timing.spring.open.damping'),
        (r'close: \{ response: (0\.42), damping: 1 \}','timing.spring.close.response'),
        (r'peek: \{ response: (0\.32), damping: 0\.68 \}','timing.spring.peek.response')]),
    ('token-monitor','notch-spring-morph','src/electron/notch/geometry.js',[
        (r'overshoot: (0\.12),','properties.overshoot_share')]),
    ('token-monitor','notch-spring-morph','src/electron/renderer/notch/notch.css',[
        (r'blur\(calc\(\(1 - var\(--notch-content-progress, 0\)\) \* (10)px\)\)','properties.content_blur_px')]),
    ('token-monitor','edge-dock-card-spring','src/electron/cardSpring.js',[
        (r'const CARD_MOVE_MS = (650);','timing.duration_ms.move'),
        (r'CARD_SPRING = Object\.freeze\(\{ response: (0\.5), damping: 0\.86 \}\)','timing.spring.response'),
        (r'CARD_SPRING = Object\.freeze\(\{ response: 0\.5, damping: (0\.86) \}\)','timing.spring.damping')]),
    ('token-monitor','edge-dock-card-spring','src/electron/renderer/cardSwitch.js',[
        (r"const timing = \{ duration: (160), easing: 'ease-in-out'",'timing.duration_ms.crossfade')]),
    ('token-monitor','edge-dock-card-spring','src/electron/cardWindow.js',[
        (r'const CARD_FADE_IN_MS = (150);','timing.duration_ms.fade_in'),
        (r'const CARD_FADE_OUT_MS = (120);','timing.duration_ms.fade_out')]),
    ('token-monitor','edge-dock-card-spring','src/electron/edgeDock/controller.js',[
        (r'const RAIL_UNFURL_MS = (600);','timing.duration_ms.rail_unfurl')]),
    ('token-monitor','breakdown-flip-reorder','src/electron/renderer/breakdownRenderPolicy.js',[
        (r'const MAX_ANIMATED_BREAKDOWN_ROWS = (40);','properties.max_animated_rows')]),
    ('token-monitor','breakdown-flip-reorder','src/electron/renderer/breakdownMotion.js',[
        (r"\], \{ duration: (280), easing: 'cubic-bezier\(0\.22, 1, 0\.36, 1\)' \}\);",'timing.duration_ms.reorder'),
        (r"\], \{ duration: (240), delay, easing: 'cubic-bezier\(0\.22, 1, 0\.36, 1\)', fill: 'backwards' \}\);",'timing.duration_ms.enter'),
        (r'Math\.min\(enteringIndex, 6\) \* (18);','timing.delay_ms.stagger_step'),
        (r'translate3d\(0, (7)px, 0\)','properties.enter_offset_y_px')]),
    ('token-monitor','breakdown-flip-reorder','src/electron/renderer/rowNumberMotion.js',[
        (r'function animate\(el, from, to, duration = (420),','timing.duration_ms.bar_and_count')]),
    ('token-monitor','topology-waveguide-pulse','src/electron/renderer/dashboard/topologyBeams.js',[
        (r'let durationMs = (2900);','timing.duration_ms'),
        (r'const TRAVEL_END = (0\.22);','properties.travel_end_phase'),
        (r'const FADE_IN_END = (0\.025);','properties.fade_in_end_phase'),
        (r'const BEAM_END = (0\.25);','properties.beam_end_phase'),
        (r'smoothstep\(0, (160), Math\.max','properties.rate_saturation_tps')]),
    ('token-monitor','topology-waveguide-pulse','src/electron/renderer/dashboard/dashboard.css',[
        (r'--topo-dur: (2\.9)s;','timing.duration_ms',1000)]),
    ('token-monitor','live-rate-sparkline-morph','src/electron/renderer/liveRateCard.js',[
        (r'const TRANSITION_MS = (500);','timing.duration_ms.path_morph'),
        (r"\], \{ duration: (480), easing: 'ease-in-out' \}\);",'timing.duration_ms.dot_pulse'),
        (r"\{ r: '(3\.55)px', opacity: 0\.78, offset: 0\.38 \}",'properties.dot_peak_radius_px'),
        (r'const inset = \(b\.x - a\.x\) \* (0\.14);','properties.bezier_handle_inset_ratio')]),
    ('token-monitor','live-rate-sparkline-morph','src/electron/renderer/styles.css',[
        (r'animation: live-token-rate-flash (620)ms cubic-bezier\(0\.22, 1, 0\.36, 1\);','timing.duration_ms.footer_flash')]),
    ('token-monitor','hover-overflow-marquee','src/electron/renderer/overflowText.js',[
        (r'\}, (240)\);','timing.delay_ms'),
        (r'motion\.duration = Math\.max\((240), Math\.abs\(distance - motion\.from\) \* 10\);','timing.duration_ms.min'),
        (r'Math\.abs\(distance - motion\.from\) \* (10)\);','properties.ms_per_px')]),
    ('token-monitor','hover-overflow-marquee','src/electron/renderer/styles.css',[
        (r'mask-image: linear-gradient\(to right, #000 calc\(100% - (24)px\), transparent\);','properties.fade_mask_width_px')]),
    # 2026-12-27 扩展批次（24 项高价值复杂动画证据绑定）
    ('cherry-studio-app','bottom-tab-loupe-shader','packages/ui/src/components/bottom-tab-bar/bottom-tab-bar-lens-frame/bottom-tab-bar-loupe-shader.ts',[
        (r'LOUPE_CANVAS_BLEED_X = (24)','properties.canvas_bleed_x_px')]),
    ('cherry-studio-app','dot-matrix-loaders','packages/ui/src/components/loading/dot-matrix-square-19.tsx',[
        (r'CYCLE_DURATION_MS = (1700)','timing.duration_ms.square19')]),
    ('cherry-studio-app','dot-matrix-loaders','packages/ui/src/components/loading/dot-matrix-square-20.tsx',[
        (r'CYCLE_DURATION_MS = (1600)','timing.duration_ms.square20')]),
    ('cherry-studio-app','dot-matrix-loaders','packages/ui/src/components/loading/prism-sweep.tsx',[
        (r'CYCLE_DURATION_MS = (1400)','timing.duration_ms.prism')]),
    ('mihon','chapter-download-wavy','app/src/main/java/eu/kanade/presentation/manga/components/ChapterDownloadIndicator.kt',[
        (r'INDICATOR_AMPLITUDE = (0\.6)f','properties.amplitude'),
        (r'IndicatorWavelength = (7)\.dp','properties.wavelength_dp'),
        (r'IndicatorSize = (26)\.dp','properties.indicator_size_dp')]),
    ('mihon','nav-avd-morph','app/src/main/res/drawable/animated_caret_flip.xml',[
        (r'android:duration="(300)"','timing.duration_ms.caret')]),
    ('mihon','nav-avd-morph','app/src/main/res/drawable/animated_more_enter.xml',[
        (r'android:duration="(83)"','timing.duration_ms.dot_hop')]),
    ('cherry-studio','browser-cursor-spring','src/renderer/components/BrowserCursorAnimation.ts',[
        (r'response = (0\.13)','timing.spring.response_s'),
        (r'dampingFraction = (0\.85)','timing.spring.damping_fraction')]),
    ('cherry-studio','painting-skeleton-reveal','src/renderer/pages/paintings/components/PaintingSkeletonSurface.tsx',[
        (r'MAX_GRID_CELLS = (256)','properties.max_grid_cells'),
        (r'BLINK_DURATION_MS = (2000)','timing.duration_ms.blink'),
        (r'CELL_FADE_DURATION_MS = (600)','timing.duration_ms.fade')]),
    ('droiddeck','frost-freeze-thaw','app/src/main/java/com/droiddeck/launcher/ui/SessionFrost.kt',[
        (r'CRYSTALS = (34)','properties.crystals'),
        (r'SHARDS = (46)','properties.shards'),
        (r'FROST_CARD_SCALE = (0\.82)f','properties.card_scale')]),
    ('droiddeck','empty-library-coin-ripple','app/src/main/java/com/droiddeck/launcher/ui/EmptyLibrary.kt',[
        (r'RIPPLE_MS = (1250)f','timing.duration_ms.ripple'),
        (r'IMPACT = (2200)f','timing.duration_ms.impact')]),
    ('droiddeck','drop-sheet','app/src/main/java/com/droiddeck/launcher/ui/DropSheet.kt',[
        (r'DROP_PIECES = (12)','properties.pieces')]),
    ('droiddeck','flight-dot-hop','app/src/main/java/com/droiddeck/launcher/ui/SharedMotion.kt',[
        (r'Motion\.tw\((150), easing','timing.duration_ms.collapse'),
        (r'Motion\.tw\((300), easing','timing.duration_ms.flight')]),
    ('uiverse-galaxy','crystal-pyramid-3d','loaders/andrew-demchenk0_orange-monkey-2.html',[
        (r'animation: spin (4)s','timing.duration_ms',1000),
        (r'rotateX\((-20)deg\)','properties.tilt_x_deg')]),
    ('uiverse-galaxy','gooey-liquid-ring','loaders/fanishah_wicked-wasp-20.html',[
        (r'stdDeviation="(7)"','properties.blur_std_dev'),
        (r'r="(64)"','properties.radius_px'),
        (r'stroke-dashoffset: (-403)px','properties.dashoffset_end_px')]),
    ('uiverse-galaxy','spring-blend-tabs','Radio-buttons/Admin12121_cold-bobcat-20.html',[
        (r'mix-blend-mode: (difference);',None)]),
    ('uiverse-galaxy','paper-plane-send','Buttons/marcelodolza_fat-zebra-11.html',[
        (r'animation: takeOff (0\.8)s','timing.duration_ms.takeoff',1000)]),
    ('uiverse-galaxy','galaxy-starfield-button','Buttons/elijahgummer_breezy-liger-35.html',[
        (r'animation: (4)s shootingStar','timing.duration_ms.meteor_primary',1000)]),
    ('uiverse-galaxy','split-3d-flip-button','Buttons/nima-mollazadeh_jolly-cow-72.html',[
        (r'transform-origin: 50% 50% (-25)px;','properties.origin_z_px')]),
    ('uiverse-galaxy','reduced-motion-trail-switch','Toggle-switches/Type-Delta_smart-fox-47.html',[
        (r'(ballTrace_toggleMotionOff9371B)',None)]),
    ('uiverse-galaxy','plus-minus-3d-switch','Toggle-switches/Nawsome_dry-treefrog-99.html',[
        (r'perspective: (240)px;','properties.perspective_px')]),
    ('uiverse-galaxy','morph-download-pill','Toggle-switches/Na3ar-17_evil-dragon-24.html',[
        (r'animation: installed 0\.4s ease (3\.5)s forwards;','timing.duration_ms.expand_delay',1000)]),
    ('uiverse-galaxy','conic-border-input','Inputs/Akshdeep74644_dry-mouse-37.html',[
        (r'@property (--angle)',None)]),
    ('uiverse-galaxy','goo-emitter-loader','loaders/Nawsome_terrible-dog-7.html',[
        (r'stdDeviation="(10)"','properties.blur_std_dev')]),
    ('uiverse-galaxy','isometric-cube-slide','loaders/Nawsome_cold-liger-90.html',[
        (r'--duration: (800)ms;','timing.duration_ms')]),
    ('uiverse-galaxy','flip-book-loader','loaders/Nawsome_curly-goose-54.html',[
        (r'perspective: (600)px;','properties.perspective_px')]),
    ('uiverse-galaxy','neon-star-mask-loader','loaders/VashonG_sour-bat-79.html',[
        (r'stroke-dashoffset: (496);','end_state.dashoffset')]),
    ('uiverse-galaxy','command-glow-search','Inputs/marcelodolza_grumpy-eel-20.html',[
        (r'(--ease-elastic):',None)]),
    ('uiverse-galaxy','golden-pass-one-div','Cards/Galahhad_breezy-insect-49.html',[
        (r'backface-visibility: (hidden);',None)]),
    ('ui-moments','tide-progress','gallery/originals/index.html',[
        (r'id="(tide-progress)"',None)]),
    ('ui-moments','leaf-tabs','gallery/originals/index.html',[
        (r'translateZ\((14)px\)','properties.lift_z_px')]),
    ('ui-moments','pull-cord','gallery/originals/color.html',[
        (r'id="(pull-cord)"',None)]),
    ('ui-moments','merge-drops','gallery/originals/visual.html',[
        (r'stdDeviation="(7)"','properties.blur_std_dev')]),
    ('ui-moments','elastic-string','gallery/originals/gestures.html',[
        (r'id="(elastic-string)"',None)]),
    ('cyime','keyboard-background-motion','app/src/main/java/com/kingzcheung/xime/ui/theme/KeyboardBackgroundMotion.kt',[
        (r'MAX_SCALE = (1\.12)f','properties.max_scale'),
        (r'FRAME_INTERVAL_MS = (50)L','timing.duration_ms.frame_min'),
        (r'MAX_FRAME_INTERVAL_MS = (400)L','timing.duration_ms.frame_max'),
        (r'RETURN_FADE_MS = (800)L','timing.duration_ms.return_fade')]),
    ('cyime','sound-ribbon-spectrum','app/src/main/java/com/kingzcheung/xime/ui/caption/SoundRibbon.kt',[
        (r'ATTACK = (32)f','properties.attack_rate'),
        (r'RELEASE = (7)f','properties.release_rate'),
        (r'POINTS = (128)','properties.points')]),
    ('token-monitor','recap-particle-theatre','src/electron/renderer/dashboard/recap/engine.js',[
        (r'FLIGHT_SECONDS = (1\.9)','properties.flight_seconds'),
        (r'BLOOM_LEVELS = (6)','properties.bloom_levels'),
        (r'RUN_ON = (8)','properties.run_on'),
        (r'SMEAR_PARTS = (6)','properties.smear_parts')]),
    ('token-monitor','activity-skyline-3d','src/electron/renderer/dashboard/activitySkyline3d.js',[
        (r'MIN_PITCH = (0\.22)','properties.min_pitch'),
        (r'MAX_PITCH = (1\.34)','properties.max_pitch'),
        (r'MAX_H = (3\.55)','properties.max_height')]),
    ('token-monitor','recap-invite-particle-gather','src/electron/renderer/recapInvite.js',[
        (r'GATHER_MS = (1800)','timing.duration_ms'),
        (r'scale = (4)','properties.sample_scale')]),
    ('token-monitor','quota-reset-and-ghost-drain','src/electron/renderer/limits/resetMotion.js',[
        (r'FULL_PERCENT = (99\.5)','properties.full_percent'),
        (r'900 \+ \(Math\.abs\(to - from\) \* (7)\)','properties.duration_slope_ms_per_pct')]),
    ('token-monitor','quota-reset-and-ghost-drain','src/electron/renderer/limits/resetAnimator.js',[
        (r'GLOW_MS = (700)','timing.duration_ms.glow'),
        (r'GLOW_LEAD_MS = (252)','timing.duration_ms.glow_lead')]),
    ('token-monitor','pointer-drag-reorder-engine','src/electron/renderer/rowDragController.js',[
        (r'DEFAULT_DRAG_THRESHOLD = (4)','properties.drag_threshold_px')]),
]:
    bind(pid,slug,path,rows)
bind('sonner','stack-unfold','src/index.tsx',[(r'const GAP = (\d+)','properties.gap_px'),(r'VISIBLE_TOASTS_AMOUNT = (\d+)','properties.visible')])
bind('sonner','stack-unfold','src/styles.css',[(r'transition: transform (\d+)ms, opacity','timing.duration_ms')])
bind('sonner','swipe-dismiss','src/index.tsx',[(r'SWIPE_THRESHOLD = (\d+)','properties.distance_px'),(r'velocity > ([\d.]+)','properties.velocity_px_ms'),(r'TIME_BEFORE_UNMOUNT = (\d+)','properties.unmount_ms')])
bind('sonner','swipe-dismiss','src/styles.css',[(r'animation-duration: (\d+)ms;','timing.duration_ms')])
lite='packages/number-flow/src/lite.ts'
bind('number-flow','digit-carry',lite,[(r'duration: (\d+),','timing.duration_ms'),(r'max \?\? (\d+)','properties.max_digit')])
bind('number-flow','width-reflow',lite,[(r'duration: (\d+),','timing.duration_ms.transform'),(r'opacityTiming: { duration: (\d+)','timing.duration_ms.opacity')])
for slug in ['retain-position','delayed-add','pinned-remove']:
    bind('auto-animate',slug,'src/index.ts',[(r'duration: (\d+), easing: "ease-in-out"','timing.duration_ms',1.5 if slug=='delayed-add' else 1)])
bind('auto-animate','delayed-add','src/index.ts',[(r'duration \* ([\d.]+)','properties.duration_factor'),(r'offset: ([\d.]+)','properties.hold_offset')])
bind('auto-animate','pinned-remove','src/index.ts',[(r'zIndex: "(\d+)"','properties.z_index')])
embla='packages/embla-carousel/src/components/'
bind('embla-carousel','snap-seek',embla+'Options.ts',[(r'duration: (\d+),','properties.divisor')])
bind('embla-carousel','snap-seek',embla+'Engine.ts',[(r'const friction = ([\d.]+)','properties.friction')])
bind('embla-carousel','snap-seek',embla+'Animations.ts',[(r'fixedTimeStep = 1000 / (\d+)','properties.hz')])
bind('embla-carousel','snap-seek',embla+'ScrollBody.ts',[(r'mathAbs\(displacement\) < ([\d.]+)','properties.epsilon_px')])
bind('embla-carousel','snap-seek',embla+'DragHandler.ts',[(r'snapForceBoost = { mouse: (\d+)','properties.mouse_boost'),(r'snapForceBoost = { mouse: \d+, touch: (\d+)','properties.touch_boost')])
bind('embla-carousel','edge-return',embla+'ScrollBounds.ts',[(r'pullBackThreshold = percentOfView.measure\((\d+)','properties.pull_pct'),(r'edgeOffsetTolerance = percentOfView.measure\((\d+)','properties.tolerance_pct'),(r'frictionLimit = Limit\(([\d.]+)','properties.min_ratio'),(r'frictionLimit = Limit\([\d.]+, ([\d.]+)','properties.max_ratio')])
bind('embla-carousel','edge-return',embla+'DragHandler.ts',[(r'useFriction\((0\.\d+)\)','properties.drag_friction'),(r'useDuration\((0\.\d+)\)','properties.drag_divisor')])
for slug in ['focal-zoom','step-reset']:
    bind('panzoom',slug,'src/panzoom.ts',[(r'step: ([\d.]+),','properties.step')])
bind('panzoom','focal-zoom','src/panzoom.ts',[(r'wheel \* opts.step\) / (\d+)','properties.divisor'),(r'minScale: ([\d.]+),','properties.min_scale'),(r'maxScale: ([\d.]+),','properties.max_scale')])
bind('panzoom','step-reset','src/panzoom.ts',[(r'duration: (\d+),','timing.duration_ms'),(r'startScale: (\d+),','properties.initial_scale'),(r'startX: (\d+),','properties.start_x'),(r'startY: (\d+),','properties.start_y')])
fluid_kt='fluid-slider/src/main/kotlin/com/ramotion/fluidslider/FluidSlider.kt'
bind('fluid-slider-android','bubble-lift',fluid_kt,[
    (r'ANIMATION_DURATION = (\d+)','timing.duration_ms'),(r'METABALL_RISE_DISTANCE = ([\d.]+)f','properties.travel_h'),
    (r'BAR_VERTICAL_OFFSET = ([\d.]+)f','properties.bar_top_h')])
bind('fluid-slider-android','metaball-bridge',fluid_kt,[
    (name+r' = ([\d.]+)','properties.'+field) for name,field in [
    ('BOTTOM_CIRCLE_DIAMETER','lower_diameter_h'),('TOP_CIRCLE_DIAMETER','upper_diameter_h'),
    ('METABALL_MAX_DISTANCE','max_distance_h'),('TOP_SPREAD_FACTOR','top_spread'),
    ('BOTTOM_START_SPREAD_FACTOR','bottom_start'),('BOTTOM_END_SPREAD_FACTOR','bottom_end'),
    ('METABALL_HANDLER_FACTOR','handle')]])
paper_id='paper-onboarding'
bind(paper_id,'point-flood','Source/PaperOnboarding.swift',[(r'centerPosition: postion, duration: ([\d.]+)','timing.duration_ms',1000)])
bind(paper_id,'point-flood','Source/FillAnimationView/FillAnimationView.swift',[
    (r'bounds.size.height\) \* ([\d.]+)','properties.radius_factor'),(r'arcCenter: position, radius: (\d+),','start_state.radius_pt')])
bind(paper_id,'page-focus','Source/PageView/PageView.swift',[
    (r'var duration: Double = ([\d.]+)','timing.duration_ms.track',1000),
    (r'var duration: Double = ([\d.]+)','timing.duration_ms.item',500),
    (r'duration: duration \* ([\d.]+)','properties.item_factor'),
    (r'var space: CGFloat = (\d+)','properties.gap_pt'),(r'pageView.alpha = ([\d.]+)','properties.alpha')])
bind(paper_id,'page-focus','Source/PageView/Item/PageViewItem.swift',[(r'lineWidth: CGFloat = (\d+)','properties.stroke_pt')])
bind(paper_id,'page-focus','Source/PaperOnboardingDataSource.swift',[
    (r'onboardinPageItemRadius\(\) -> CGFloat \{\s+return (\d+)','start_state.radius_pt'),
    (r'onboardingPageItemSelectedRadius\(\) -> CGFloat \{\s+return (\d+)','end_state.radius_pt')])
bind(paper_id,'content-exchange','Source/OnboardingContentView/OnboardingContentView.swift',[
    (r'showDuration: Double = ([\d.]+)','timing.duration_ms.show',1000),
    (r'hideDuration: Double = ([\d.]+)','timing.duration_ms.hide',1000),
    (r'dyOffsetAnimation: CGFloat = (\d+)','properties.offset_pt'),
    (r'titleCenterConstraint\?\.constant /= (\d+)','properties.title_show_divisor'),
    (r'titleCenterConstraint\?\.constant \*= ([\d.]+)','properties.title_hide_multiplier')])
for variant in ('behind','stretch','scroll','drawer'):
    bind('flutter-slidable',variant+'-reveal','lib/src/controller.dart',[
        (r'_defaultMovementDuration = Duration\(milliseconds: (\d+)','timing.duration_ms'),
        (r'kDefaultExtentRatio = ([\d.]+)','properties.extent_ratio')])
    bind('flutter-slidable',variant+'-reveal','lib/src/action_pane.dart',[
        (r'openThreshold = widget.openThreshold \?\? widget.extentRatio / (\d+)','properties.open_divisor'),
        (r'closeThreshold = widget.closeThreshold \?\? widget.extentRatio / (\d+)','properties.close_divisor')])
driver_root='packages/driver/src/'
bind('driver-js','stage-transfer',driver_root+'core/context.ts',[
    (r'duration: (\d+),','timing.duration_ms'),(r'overlayOpacity: ([\d.]+),','properties.opacity'),
    (r'stagePadding: (\d+),','properties.padding_px'),(r'stageRadius: (\d+),','properties.radius_px')])
bind('driver-js','stage-transfer',driver_root+'tour/highlight.ts',[(r'timeRemaining <= duration / (2)',None)])
bind('driver-js','blocked-nudge',driver_root+'styles/driver.css',[
    (r'--driver-nudge-distance, (\d+)px','properties.distance_px'),
    (r'--driver-nudge-duration, (\d+)ms','timing.duration_ms'),
    (r'box-shadow: 0 0 0 (\d+)px var\(--driver-nudge-color','properties.ring_px')])
bind('driver-js','blocked-nudge',driver_root+'tour/nudge.ts',[(r'nudgeDuration\(\) \+ (\d+)','properties.cleanup_extra_ms')])
for mark in ['return-stroke','line-highlight','group-sequence']:
    bind('rough-notation',mark,'src/model.ts',[(r'DEFAULT_ANIMATION_DURATION = (\d+)',
        'timing.default_item_ms' if mark=='group-sequence' else 'timing.duration_ms')])
    if mark!='group-sequence':
        bind('rough-notation',mark,'src/render.ts',[(r'iterations = config.iterations \|\| (\d+)','properties.passes')])
bind('rough-notation','return-stroke','src/render.ts',[(r'config.strokeWidth \|\| (\d+)','properties.stroke_px'),
    (r'return \[5, 5, (\d+), 5\]','properties.padding_bottom_px')])
bind('rough-notation','line-highlight','src/render.ts',[(r'strokeWidth = rect.h \* ([\d.]+)','properties.height_factor'),
    (r"roughness: type === 'highlight' \? (\d+)",'properties.roughness')])
for mode,rows in {
    'cover-flow':[(r'transform3D\.m34 = (-[\d.]+)','m34'),(r'translationZ = -itemSpacing \* ([\d.]+)','z_factor',-1)],
    'cube-turn':[(r'case \.cubic:[\s\S]*?transform3D\.m34 = (-[\d.]+)','m34'),(r'theta = position \* \.pi \* ([\d.]+)','quarter_turn_deg',180)],
    'wheel-orbit':[(r'count: CGFloat = (\d+)','divisions'),(r'abs\(position\) < ([\d.]+) \? 1','alpha_threshold'),(r'-pagerView.itemSize.width \* ([\d.]+)','gap_factor',-1)],
    'stack-spacing':[(r'open var minimumScale: CGFloat = ([\d.]+)','scale_floor'),(r'-self.minimumScale \* (0\.6)','overlap_factor'),(r'-self.minimumScale \* (0\.2)','linear_factor')],
    'zoom-out':[(r'case \.zoomOut:\s+self.minimumScale = ([\d.]+)','scale_floor'),(r'vertMargin\*(\d+)','cross_margin_multiplier')],
    'depth-reveal':[(r'case \.depth:\s+self.minimumScale = ([\d.]+)','scale_floor')],
    'cross-fade':[(r'alpha = (1) - abs\(position\)','alpha_peak')]
}.items():
    bind('fs-pager-view',mode,'Sources/FSPageViewTransformer.swift',[(r,'properties.'+key,*scale) for r,key,*scale in rows])
for pid in ('uiverse-galaxy','ui-moments','ghost-downloader-3','cyime','token-monitor','sonner','number-flow','auto-animate','embla-carousel','panzoom','fluid-slider-android','paper-onboarding','flutter-slidable','driver-js','rough-notation','fs-pager-view'):
    check(load(ROOT/f'projects/{pid}/references/acquisition.json')['commit']==manifests[pid]['commit'],f'{pid} acquisition differs')
    for f in ROOT.glob(f'projects/{pid}/animations/*/spec.json'):
        check(any(b[:2]==(pid,f.parent.name) for b in bindings),f'Unbound {pid} animation '+f.parent.name)
evidence=[]
for binding in bindings:
    pid,slug,path,pattern,pointer,*factor=binding
    owner=load(ROOT/f'projects/{pid}/animations/{slug}/spec.json')['sources'][0]['commit']
    source=(snapshot(pid,owner)/path).read_text(encoding='utf-8-sig')
    match=re.search(pattern,source)
    check(match is not None,'Missing numeric evidence '+pid+'/'+slug+': '+pattern)
    if not match:continue
    if pointer is None:
        evidence.append(dict(project=pid,animation=slug,source_commit=owner,source_path=path,line=source[:match.start(1)].count('\n')+1,pattern=pattern,spec_pointer=None,value=match.group(1)))
        continue
    actual=load(ROOT/f'projects/{pid}/animations/{slug}/spec.json')
    for k in pointer.split('.'):actual=actual[int(k)] if isinstance(actual,list) else actual[k]
    expected=float(match.group(1))*(factor[0] if factor else 1)
    check(actual==expected,'Parameter differs '+pid+'/'+slug+'/'+pointer)
    evidence.append(dict(project=pid,animation=slug,source_commit=owner,source_path=path,line=source[:match.start(1)].count('\n')+1,pattern=pattern,spec_pointer=pointer,value=actual))
# Check delegated values were not filled with guessed numbers.
for pid,slug in [('mihon','shared-axis-navigation'),('cherry-studio-app','image-zoom'),('cherry-studio-app','native-bottom-sheet'),('cherry-studio','smooth-scroll'),('ghost-downloader-3','segmented-progress-easing'),('cyime','split-keyboard-join-spring'),('token-monitor','notch-spring-morph')]:
    spec=load(ROOT/f'projects/{pid}/animations/{slug}/spec.json')
    check(spec['timing']['duration_ms'] is None,'Guessed duration '+pid+'/'+slug)
    if slug=='shared-axis-navigation':
        content=(WORK/manifests[pid]['source_snapshot']/'app/src/main/java/eu/kanade/presentation/util/Navigator.kt').read_text(encoding='utf-8-sig')
        check('materialSharedAxisX(' in content and 'rememberSlideDistance()' in content,'Shared-axis delegated source changed')
        evidence.append(dict(project=pid,animation=slug,delegated=True,source_path='app/src/main/java/eu/kanade/presentation/util/Navigator.kt',duration=None))
check(load(ROOT/'projects/ghost-downloader-3/animations/setting-group-collapse/spec.json')['timing']['duration_ms']['chevron_rotation'] is None,'Guessed chevron duration ghost-downloader-3/setting-group-collapse')
check(load(ROOT/'projects/ghost-downloader-3/animations/progress-toast-fill/spec.json')['timing']['duration_ms']['toast_show_hide'] is None,'Guessed toast show/hide ghost-downloader-3/progress-toast-fill')
check(load(ROOT/'projects/token-monitor/animations/live-rate-sparkline-morph/spec.json')['timing']['easing']['path_morph'] is None,'Guessed WAAPI easing token-monitor/live-rate-sparkline-morph')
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
        recorder=ROOT/'tools/record-motion.cjs'
        # Reconstruct immutable older recorder versions by removing only later
        # timeline additions. Any other byte change requires a new capture.
        version=recorder.read_bytes()
        excluded=set()
        for digest,pattern,owners in (
            ('154320c1c104bbf873c50dc61dfcfaf590f4fa45f9d251356ebe7507555c5d32',rb"(?m)^(?:  380[1-7]:|    if\(e\.project==='fs-pager-view'\)).*\n",{'fs-pager-view'}),
            ('7b86779302478a63cf090f847dd6dde91bd66e467296b79c3f6dac30256a18ff',rb'(?m)^  (?:1801|2801):.*\n',{'driver-js','rough-notation'}),
            ('3d242742839fef21261a9e88095bcfd074528e16df5d7315ef5be3855488a391',rb'(?m)^  870[1-4]:.*\n',{'flutter-slidable'}),
            ('c63df1aeafe96a939bc2e358dd15a93b5e063e3928590cd3f47c56bd4be3f96a',rb'(?m)^  (?:6701|7701):.*\n',{'fluid-slider-android','paper-onboarding'}),
            ('7cbee700f7768d8006a777024d66bffdaed91e00f3171643d15a7aa5797b4320',rb'(?m)^  (?:4701|5701):.*\n',{'embla-carousel','panzoom'}),
            ('690ff4502a747988722ac65b6209035f559fa68fe7402ae6e6bc44bcc18d4be1',rb'(?m)^  (?:1701|2701|3701):.*\n',{'sonner','number-flow','auto-animate'})):
            if hashlib.sha256(version).hexdigest()==clip['recorder_sha256']:break
            excluded.update(owners)
            version=re.sub(pattern,b'',version)
            check(hashlib.sha256(version).hexdigest()==digest,'Historical recorder differs '+key)
        check(pid not in excluded and hashlib.sha256(version).hexdigest()==clip['recorder_sha256'],'Recorder differs '+key)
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
