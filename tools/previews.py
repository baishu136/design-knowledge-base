"""Stable aliases and two-level preview guides. Never derive codes from sort order."""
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
HINTS = {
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
        page=render('frame.html',dict(id=key,title=spec['display_name'],hint=hint,diff=diff,html=html,css=css,js=js,
            project=pid,brand=BRANDS[pid],source=escape(spec['sources'][0]['url']),repo=p['repo'],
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
        if kind=='animation':
            r.update(source_commit=spec['sources'][0]['commit'],original_stack=spec['dependencies'])
            r['related_resource_ids'].append(pid+'.reference.motion-review')
            gif=f'previews/{pid}/{code}.gif'
            if (ROOT/gif).is_file():
                r['recording_path']=gif
                r['documents'].append(gif)
        r['keywords'].append(code)
        if key in MOTION:
            hint,diff,*_=MOTION[key]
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
                upstream_license=spec['license'],scope=hint,differences=diff,requirements='本地打开 demo.html，使用现代浏览器。',
                verification=status,runtime_scope=scope,visual_runtime_verified=bool(verified),sources=spec['sources'],
                runtime_evidence='preview-validation.json' if verified else None))
            add(exid,pid,'example',name+' · HTML',hint,r['doc_path'],meta,[path],[key],docs=[r['doc_path'],meta],verification=status)
            resources[-1].update(platforms=['Web'],license=license,upstream_license=spec['license'],runtime_scope=scope)
        else:
            component=path.split('/components/')[-1].split('/')[0] if '/components/' in path else slug
            hint=HINTS.get(slug) or STUDIES[pid+'.component.'+component]['hint']
        entries.append(dict(code=code,id=key,project=pid,brand=BRANDS[pid],type=kind,name=name,hint=hint,path=path,doc=r['doc_path']))
    entries.sort(key=lambda e:e['code'])
    if {e['id'] for e in entries} != set(CODES):
        raise ValueError('Preview registry and resource catalog disagree')
    payload=json.dumps(dict(schema_version='1.0',date=date,entries=entries),ensure_ascii=False,indent=2)
    (ROOT/'previews/index.json').write_bytes((payload+'\n').encode('utf8'))
    index=['# 预览引导清单','',
           f'**[打开交互预览]({SITE})** · 先选项目，再点带四位代号的名称或动图。动画来自本库独立 HTML 演示的浏览器录制，真实设备效果请看各自的验证范围。','',
           '[下载仓库 ZIP](https://github.com/baishu136/design-knowledge-base/archive/refs/heads/main.zip) 并解压后，双击 [离线预览](index.html)，支持按代号、项目或名称搜索，也可直接打开各自的 HTML。','',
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
    html=render('previews.html',dict(entries=json.dumps(entries,ensure_ascii=False,indent=2)))
    (ROOT/'previews/index.html').write_bytes(html.encode('utf8'))
    add(guide,'shared','guide','预览引导清单','按项目和四位代号检索所有控件与动画','previews/README.md',
        'previews/index.json',['previews/index.html'],[pid+'.reference.previews' for pid in order],
        ['previews/README.md','previews/codes.json','previews/index.json','previews/index.html'],['original-reimplementation'])
    add('knowledge-base.motion-recordings','shared','reference','Web 演示动图记录','按代号追踪 Chromium 录制动作、HTML 与 GIF 哈希',
        'previews/recordings.json','previews/recordings.json',['tools/record-motion.cjs'],[guide],verification=['original-reimplementation'])
    if report_path.exists():
        add('knowledge-base.preview-validation','shared','reference','预览路径和交互检查','离线 Chromium 路由、代号与交互证据',
            'preview-validation.json','preview-validation.json',['tools/check-previews.cjs'],[guide],verification=['original-reimplementation'])
