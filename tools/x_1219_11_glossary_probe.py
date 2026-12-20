#!/usr/bin/env python3
"""v3.200 탐색 — 용어사전 89개 펼침 글자 전수: 마크다운 기호·도·mm·도스."""
import json, pathlib, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE=(sys.argv[1] if len(sys.argv)>1 else '').rstrip('/')
JS = r"""() => {
  const items = [...document.querySelectorAll('#glossaryList .gloss-item')];
  items.forEach(d => { d.open = true; });
  const out = items.map(d => ({term: (d.querySelector('summary span')||{}).innerText || '', txt: d.innerText}));
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=(None,BASE) if BASE else T.local_server()
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#glossary',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1500)
    d=json.loads(pg.evaluate(JS))
    alltxt='\n'.join(x['txt'] for x in d)
    print('items', len(d))
    print('--- lines', len(re.findall(r'^---\s*$', alltxt, re.M)))
    print('## lines', len(re.findall(r'^## ', alltxt, re.M)))
    print('> lines', len(re.findall(r'^> ', alltxt, re.M)))
    print('backticks', alltxt.count('`'))
    print('dash-bullets', len(re.findall(r'^- ', alltxt, re.M)))
    print('도 angles', re.findall(r'[0-9]도(?!로)', alltxt))
    print('mm spaced', re.findall(r'[0-9] mm', alltxt))
    print('도스', alltxt.count('도스'), '다우스', alltxt.count('다우스'))
    print('라이브뷰', alltxt.count('라이브뷰'))
    # specifics
    for x in d:
        if re.search(r'^---\s*$', x['txt'], re.M) and len(x['txt'])<200:
            print('  [--- only]', x['term'])
    # sample
    for x in d:
        if '코로나' in x['term'] or '분해능' in x['term']:
            print('SAMPLE', x['term'], '::', x['txt'][:500].replace('\n',' | '))
    # store
    pathlib.Path('/workspace/tmp/v3200/glossary_open_before.json').write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
    srv and srv.shutdown(); br.close()
