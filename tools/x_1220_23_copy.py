#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1]; TAG = sys.argv[2]
SRV = None
if ARG == 'local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3215')
J = lambda x: json.loads(x) if isinstance(x, str) else x
COPY = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; const out = {};
  if (!vis) return JSON.stringify(out);
  const pick = (k, sel, needle) => { const e = [...vis.querySelectorAll(sel)].find(x => !x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if (e) out[k] = (e.innerText||'').replace(/\s+/g,' ').trim(); };
  pick('catalogSub', '.section-sub', '13만 5천 종'); pick('krmapFoot', 'p.krmap-foot', '관측 지수');
  pick('msNote', 'p.ms-note', '사진은 올릴 때'); pick('findTip1', 'p.mn-find-tip', '위쪽 탭으로');
  pick('findTip2', 'p.mn-find-tip', '기능 찾기'); pick('licLead', 'p.mn-lic-lead', '비상업적 학습');
  pick('liveSub', '.section-sub', '방위·고도로 그립니다');
  const op = [...document.querySelectorAll('#manual .op-item')];
  const low = op.find(x => (x.innerText||'').includes('지금은 낮')); if (low) out.lowSun = (low.innerText||'').replace(/\s+/g,' ').trim();
  const art = op.find(x => (x.innerText||'').includes('사신수')); if (art) out.conArt = (art.innerText||'').replace(/\s+/g,' ').trim();
  return JSON.stringify(out);
}"""
got = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    # 화면마다 필요한 것만 — 한 번씩 방문
    need = {'today': ['planetFoot'], 'live': ['liveSub'], 'catalog': ['catalogSub'], 'sites': ['krmapFoot'], 'mysky': ['msNote'], 'manual': ['findTip1','findTip2','licLead','lowSun','conArt']}
    for st, keys in need.items():
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
        pg.wait_for_timeout(900 if st not in ('live','sites') else 1200)
        if st == 'catalog':
            pg.evaluate("()=>{ const b=document.querySelector('#tabObjects'); if(b) b.click(); }"); pg.wait_for_timeout(700)
        if st == 'manual':
            pg.evaluate("()=>{ document.querySelectorAll('#manual details').forEach(x=>x.open=true); }"); pg.wait_for_timeout(400)
        d = J(pg.evaluate(COPY))
        for k in keys:
            if d.get(k): got[k] = d[k]
    ctx.close(); br.close()
if SRV: SRV.shutdown()
f = OUT / ('measure_%s.json' % TAG)
rep = json.loads(f.read_text(encoding='utf-8'))
rep['copy'] = {k: {'len': len(v), 'text': v} for k, v in got.items()}
f.write_text(json.dumps(rep, ensure_ascii=True, indent=1), encoding='utf-8')
print(TAG, json.dumps({k: len(v) for k, v in got.items()}, ensure_ascii=False))
for k in ('planetFoot','catalogSub','krmapFoot','msNote','findTip1','findTip2','licLead','liveSub','lowSun','conArt'):
    if k in got: print(' ', k, len(got[k]), '::', got[k][-70:])
