"""Stable aliases and two-level preview guides. Never derive codes from sort order."""
from html import escape
from pathlib import Path
import json
import re

from demos import BRANDS, digest, render, STUDIES
from demos.motion import MOTION

ROOT = Path(__file__).resolve().parents[1]
CODES = json.loads((ROOT/'previews/codes.json').read_text(encoding='utf8'))
if len(set(CODES.values())) != len(CODES) or any(not re.fullmatch(r'[1-9]\d{3}',c) for c in CODES.values()):
    raise ValueError('Invalid or duplicate preview code')

# Only reuse a component when the animation can be triggered there.
SHARED = {
    'cherry-studio-app': {'native-bottom-sheet':'bottom-sheet','menu-panel':'menu'},
    'cherry-studio': {'dialog':'dialog','resource-pane':'resource-pane'},
    'mihon': {'adaptive-sheet':'adaptive-sheet','combined-progress':'combined-progress'},
    'droiddeck': {'button-press':'primary-button','focus-glide':'focus-host','page-flood':'card-detail-host','lift-sheet':'lift-hero'},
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
            sha=p['commit'],short=p['commit'][:12],license=p['license']))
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
        r.update(name=name,code=code,preview_path=path)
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
           '先选项目，再点带四位代号的组件或动画名进入演示文件。每个代号只对应一条资源，排序和改名不改变代号。同一页面可以演示多个相关动作。','',
           'GitHub 文件页显示源码。[下载仓库 ZIP](https://github.com/baishu136/design-knowledge-base/archive/refs/heads/main.zip) 并解压后，双击 [离线预览](index.html)，支持按代号、项目或名称搜索，也可直接打开各自的 HTML。','',
           '已知代号时可在下表找到对应项目，或在 Skill 中执行 `python scripts/kb.py resolve 4615`。另见[代号映射](codes.json)、[完整清单](index.json)和[仓库首页](../README.md)。','',
           '| 项目 | 组件代号 | 动画代号 | 演示入口数 |','|---|---|---|---:|']
    guide='knowledge-base.preview-guide'
    for pid in order:
        group=[e for e in entries if e['project']==pid]
        def span(kind):
            values=[e['code'] for e in group if e['type']==kind]
            return '–'.join([values[0],values[-1]]) if values else '—'
        index.append(f"| [{BRANDS[pid]}]({pid}/README.md) | {span('component')} | {span('animation')} | {len(group)} |")
        body=['# '+BRANDS[pid]+' · 交互预览','',
              '[全部项目](../README.md) · [离线打开](../index.html#'+pid+') · [项目知识库](../../projects/'+pid+'/README.md)','',
              '点击名称进入 HTML 文件。下载后可在浏览器直接操作。右侧说明包含原实现、来源和验证范围。相同控件承载的不同动画按操作方式区分，独立演示只复现已注明的行为。']
        for kind,label in [('component','组件'),('animation','动画')]:
            body+=['','## '+label,'','| 演示文件 | 如何操作 | 资料 |','|---|---|---|']
            for e in group:
                if e['type']==kind:
                    hint=e['hint'].replace('|','&#124;')
                    body.append(f"| [{e['name']}](../../{e['path']}) | {hint} | [说明](../../{e['doc']}) |")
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
    if report_path.exists():
        add('knowledge-base.preview-validation','shared','reference','预览路径和交互检查','离线 Chromium 路由、代号与交互证据',
            'preview-validation.json','preview-validation.json',['tools/check-previews.cjs'],[guide],verification=['original-reimplementation'])
