"""Build portable component demos from small project-specific studies."""
from pathlib import Path
from os.path import relpath
from html import escape
from hashlib import sha256
from json import loads, dumps
from . import desktop, mobile, mihon, deck, lilt, galaxy, moments, ghost, cyime, token_monitor

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STUDIES = {}
BRANDS = {
    'fs-pager-view':'FSPagerView',
    'driver-js':'Driver.js','rough-notation':'Rough Notation',
    'flutter-slidable':'Flutter Slidable',
    'fluid-slider-android':'Fluid Slider','paper-onboarding':'Paper Onboarding',
    'embla-carousel':'Embla Carousel','panzoom':'Panzoom',
    'sonner':'Sonner','number-flow':'Number Flow','auto-animate':'AutoAnimate',
    'lilt': 'Lilt',
    'cherry-studio-app': 'Cherry Studio Mobile',
    'mihon': 'Mihon',
    'cherry-studio': 'Cherry Studio Desktop',
    'droiddeck': 'DroidDeck',
    'smooth-option-switcher': 'Smooth Option Switcher',
    'uiverse-galaxy': 'Uiverse Galaxy',
    'ui-moments': 'UI Moments',
    'ghost-downloader-3': 'Ghost Downloader 3',
    'cyime': 'CyIME',
    'token-monitor': 'Token Monitor',
}


def register(pid, module):
    def add(slug, title, hint, diff, html, css, js):
        key = pid + '.component.' + slug
        if key in STUDIES:
            raise ValueError('Duplicate demo: ' + key)
        STUDIES[key] = dict(title=title, hint=hint, diff=diff, html=html, css=css, js=js)
    module.register(add)


register('cherry-studio-app', mobile)
register('cherry-studio', desktop)
register('mihon', mihon)
register('droiddeck', deck)
register('lilt', lilt)
register('uiverse-galaxy', galaxy)
register('ui-moments', moments)
register('ghost-downloader-3', ghost)
register('cyime', cyime)
register('token-monitor', token_monitor)
from .web import install
install(STUDIES)
from .gestures import install as install_gestures
install_gestures(STUDIES)
from .native_mobile import install as install_native_mobile
install_native_mobile(STUDIES)
from .slidable import install as install_slidable
install_slidable(STUDIES)
from .focus import install as install_focus
install_focus(STUDIES)
from .pager import install as install_pager
install_pager(STUDIES)


def render(template, data):
    body = (HERE / template).read_text(encoding='utf8')
    for name, value in data.items():
        body = body.replace('@'+name.upper()+'@', value.strip())
    # 内联本地优化实拍/插画 data-URI，避免 file:// 沙箱 iframe 拦截跨文件图片与 Canvas getImageData 污染
    if template == 'frame.html' and '../../../../../assets/demo-images/' in body:
        from .img_data import IMAGES
        for fname, uri in IMAGES.items():
            body = body.replace('../../../../../assets/demo-images/' + fname, uri)
    return body.rstrip()+'\n'


def attach(p, spec, folder):
    """Existing shared HTML studies may supply their own paths and metadata."""
    study = STUDIES.get(spec['id'])
    if study:
        from previews import classify_entry
        _, _, slug = spec['id'].split('.')
        engine, stage, _, _ = classify_entry(spec['id'], p['id'], slug)
        directory = ROOT / folder / 'examples'
        directory.mkdir(exist_ok=True, parents=True)
        page = render('frame.html', dict(study, title=study['title']+'（'+spec['code']+'）', project=p['id'], id=spec['id'], brand=BRANDS[p['id']],
                      engine=engine, stage=stage, source=escape(spec['sources'][0]['url']), repo=p['repo'], sha=p['commit'],
                      short=p['commit'][:12], license=p['license']))
        (directory / 'demo.html').write_bytes(page.encode('utf8'))
        spec['example_paths'] = [folder+'/examples/demo.html']
        example_id = spec['id'].replace('.component.', '.example.component-')
        if example_id not in spec['related_resources']:
            spec['related_resources'].append(example_id)
    html = next((s for s in spec.get('example_paths',[]) if s.endswith('.html')),None)
    if not html or not html.startswith('projects/'+p['id']+'/') or '..' in Path(html).parts or not (ROOT/html).is_file():
        raise ValueError('Missing HTML component demo: '+spec['id'])
    return Path(relpath(ROOT/html,ROOT/folder)).as_posix()


def read(path):
    return loads(path.read_text(encoding='utf8'))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def publish_demos(projects, order, dump):
    evidence = ROOT/'component-validation.json'
    report = read(evidence) if evidence.exists() else {}
    records = report.get('components',{})
    entries = []
    for pid in order:
        base = ROOT/'projects'/pid
        for path in sorted(base.glob('components/*/spec.json')):
            spec = read(path)
            cid = spec['id']
            study = STUDIES.get(cid)
            html = next(p for p in spec['example_paths'] if p.endswith('.html'))
            entry = ROOT/html
            meta = entry.with_name('example.json')
            test = records.get(cid,{})
            if study:
                verified = (test.get('sha256') == digest(entry) and test.get('passed') is True
                    and report.get('probe_sha256') == digest(ROOT/'tools/check-components.cjs'))
                project = projects[pid]
                data = dict(schema_version='1.0',project=pid,component_id=cid,
                    id=cid.replace('.component.', '.example.component-'), name=study['title']+' · HTML 演示',
                    entry_file=entry.name,files=[entry.name],classification='original-reimplementation',
                    upstream_commit=project['commit'],upstream_repository=project['repository'],
                    upstream_license=project['license'],license='Independent illustrative code. See project LICENSE-NOTES.md for upstream terms.',
                    sources=spec['sources'],scope=study['hint'],differences=study['diff'],
                    requirements='现代浏览器本地打开 demo.html，无需联网或安装依赖。支持键盘焦点与减少动态偏好。',
                    verification=['original-reimplementation', 'runtime-verified' if verified else 'unverified'],
                    visual_runtime_verified=verified,
                    runtime_scope=('Chromium '+report['browser']+' · 仅测试 Web 演示。'+test['scope']) if verified else None,
                    runtime_evidence='component-validation.json' if verified else None)
                dump(meta.relative_to(ROOT).as_posix(), data)
            example = read(meta)
            entries.append(dict(id=cid, brand=BRANDS.get(pid,pid), project=pid, path=html, source=spec['display_name'],
                         title=(study['title'] if study else spec['name'])+'（'+spec['code']+'）', code=spec['code'], doc=path.with_name('README.md').relative_to(ROOT).as_posix(),
                         hint=study['hint'] if study else spec['purpose'], example=example['id']))
    gallery=render('gallery.html',{'entries':dumps(entries,ensure_ascii=False,indent=2).replace('<',r'\u003c')})
    (ROOT/'demos.html').write_bytes(gallery.encode('utf8'))
    return entries
