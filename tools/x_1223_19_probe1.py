#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.222 before 실측 탐침 — 깨진 그림, 작은 터치 표적, 잘린 글자, 화면별 세부."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

BROKEN = """() => JSON.stringify([...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).map(i => ({src:(i.getAttribute('src')||'').slice(0,120), cls:i.className.slice(0,40), w:Math.round(i.getBoundingClientRect().width)})))"""

SMALL = """() => {
  const out=[]; const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden);
  const sel='a[href], button, input, select, textarea, [role="button"], [onclick], label[for], summary';
  for (const el of document.querySelectorAll(sel)) {
    if (!vis.some(v=>v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const r=el.getBoundingClientRect(); if (r.width<1||r.height<1) continue;
    const cs=getComputedStyle(el); if (cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) continue;
    if (r.height < 42 || r.width < 42) out.push({tag:el.tagName.toLowerCase(), id:el.id||'', cls:(el.className||'').toString().slice(0,40), txt:(el.innerText||el.getAttribute('aria-label')||'').replace(/\\s+/g,' ').trim().slice(0,28), w:Math.round(r.width), h:Math.round(r.height)});
  }
  return JSON.stringify(out.slice(0,60));
}"""

CLIP = """() => {
  const out=[]; const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden);
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v=>v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const cs=getComputedStyle(el); if (cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) continue;
    if (el.children.length>0) continue;
    const t=(el.innerText||'').trim(); if (!t) continue;
    if (el.scrollWidth > el.clientWidth + 2 && cs.overflow!=='visible' && cs.textOverflow!=='ellipsis') out.push({tag:el.tagName.toLowerCase(), cls:(el.className||'').toString().slice(0,40), t:t.slice(0,30), sw:el.scrollWidth, cw:el.clientWidth});
    // vertical clip
    if (el.scrollHeight > el.clientHeight + 3 && cs.overflowY!=='visible' && cs.overflowY!=='auto' && cs.overflowY!=='scroll') out.push({tag:el.tagName.toLowerCase(), cls:(el.className||'').toString().slice(0,40), t:t.slice(0,30), sh:el.scrollHeight, ch:el.clientHeight, v:'y'});
  }
  return JSON.stringify(out.slice(0,40));
}"""

FONTS = """() => {
  const out={}; const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden);
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v=>v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const t=(el.innerText||'').trim(); if (!t || el.children.length) continue;
    const cs=getComputedStyle(el); if (cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) continue;
    const fs=parseFloat(cs.fontSize); if (fs>0 && fs<11) out[Math.round(fs*10)/10]=(out[Math.round(fs*10)/10]||0)+1;
  }
  return JSON.stringify(out);
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) broken images per state @390 and 1280
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 1000)
            b = json.loads(pg.evaluate(BROKEN))
            if b:
                res.setdefault('broken_%d' % w, {})[st] = b
        ctx.close()
    # 2) small tap targets & clipped text at 390 across states
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 1000)
        sm = json.loads(pg.evaluate(SMALL))
        cl = json.loads(pg.evaluate(CLIP))
        fn = json.loads(pg.evaluate(FONTS))
        res.setdefault('small_390', {})[st] = sm
        res.setdefault('clip_390', {})[st] = cl
        res.setdefault('fonts_390', {})[st] = fn
    ctx.close()
    # 3) desktop 1280 small targets & clip
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for st in ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'learn', 'news', 'manual', 'mypage']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 1000)
        res.setdefault('small_1280', {})[st] = json.loads(pg.evaluate(SMALL))
        res.setdefault('clip_1280', {})[st] = json.loads(pg.evaluate(CLIP))
    ctx.close()
    br.close()

out = pathlib.Path('/workspace/tools-out/probe_1223_19_1.json')
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('broken:', json.dumps(res.get('broken_390', {}), ensure_ascii=False)[:800])
print('broken1280:', json.dumps(res.get('broken_1280', {}), ensure_ascii=False)[:500])
for w in ('390', '1280'):
    print('=== small', w)
    for st, v in res.get('small_' + w, {}).items():
        if v:
            print(' ', st, len(v), '|', '; '.join('%s#%s.%s %dx%d "%s"' % (x['tag'], x['id'], x['cls'][:18], x['w'], x['h'], x['txt'][:14]) for x in v[:6]))
for w in ('390', '1280'):
    print('=== clip', w)
    for st, v in res.get('clip_' + w, {}).items():
        if v:
            print(' ', st, len(v), '|', '; '.join('%s.%s "%s" %s/%s' % (x['tag'], x['cls'][:18], x['t'][:14], x.get('sw', x.get('sh')), x.get('cw', x.get('ch'))) for x in v[:5]))
print('=== fonts 390')
for st, v in res.get('fonts_390', {}).items():
    if v: print(' ', st, v)
