#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import hashlib, json, pathlib, urllib.request
ROOT = pathlib.Path('/workspace/astronomy-site')
OUT = pathlib.Path('/workspace/screenshots/v3240/hashes.json')
FILES = ['app.js','styles.css','layout-mobile.css','layout-desktop.css','views.js','sw.js','index.html','mobile.html','desktop.html','data-notices.js','night-card.js','learn.js','learn-plus.js','gallery.js','data.js','data-extra.js','패럴랙스지도.html','learn-qna.js','records.js','mysky.js','space-ui.js']
def h(b): return hashlib.sha256(b).hexdigest()[:12]
def fetch(base, f):
    from urllib.parse import quote
    req = urllib.request.Request(base.rstrip('/') + '/' + quote(f), headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=25) as r: return r.read(), r.status
res = {}
for name, base in [('local', None), ('vercel','https://parallax-kr.vercel.app'), ('pages','https://lucasorange0302.github.io/parallax')]:
    res[name] = {}
    for f in FILES:
        if base is None:
            b = (ROOT / f).read_bytes()
        else:
            b, st = fetch(base, f)
            assert st == 200, (name, f, st)
        res[name][f] = h(b)
same = all(res['local'][f] == res['vercel'][f] == res['pages'][f] for f in FILES)
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('all same:', same)
for f in FILES:
    print(f, res['local'][f], res['vercel'][f], res['pages'][f], 'OK' if res['local'][f]==res['vercel'][f]==res['pages'][f] else 'DIFF')
