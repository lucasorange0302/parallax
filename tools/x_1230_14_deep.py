#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.228 deep scan — 하위 탭·접힌 details 를 모두 연 뒤 44px 미만 누름 표적을 찾는다.

  python3 tools/x_1228_08_deep.py https://parallax-kr.vercel.app before
  python3 tools/x_1228_08_deep.py local after
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3230')
OUT.mkdir(parents=True, exist_ok=True)

SCAN = r"""async () => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const cand = [];
  for (const el of document.querySelectorAll('button, a[href], [role="button"], input, select, summary, [onclick], [tabindex], label')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    let n = el, hiddenAnc = false;
    while (n && n !== document.body) { if (n.hidden) { hiddenAnc = true; break; } n = n.parentElement; }
    if (hiddenAnc) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    if (r.width >= 44 && r.height >= 44) continue;
    if (el.type === 'hidden') continue;
    cand.push(el);
  }
  const out = [];
  for (const el of cand) {
    el.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    const r = el.getBoundingClientRect();
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    if (cx < 0 || cy < 0 || cx > innerWidth || cy > innerHeight) continue;
    const ref = el;
    const hit = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy);
      return !!e && (e === ref || ref.contains(e) || e.contains(ref) || (e.closest && ref.closest('label') && e.closest('label') === ref.closest('label'))); };
    const h = { l: hit(-19, 0), r: hit(19, 0), t: hit(0, -19), b: hit(0, 19) };
    if (h.l && h.r && h.t && h.b) continue;
    out.push({t: String(el.innerText || el.value || el.id || el.getAttribute('aria-label') || el.getAttribute('title') || el.getAttribute('placeholder') || '').trim().replace(/\s+/g, ' ').slice(0, 22),
      cls: String(el.className || el.tagName).slice(0, 30), tag: el.tagName, type: el.type || '',
      w: Math.round(r.width), h: Math.round(r.height), hit: '' + (h.l?'L':'.') + (h.r?'R':'.') + (h.t?'T':'.') + (h.b?'B':'.')});
  }
  window.scrollTo(0, 0);
  return JSON.stringify(out);
}"""


def scan(pg, label, res):
    r = json.loads(pg.evaluate(SCAN))
    if r:
        res[label] = r
    print('--', label, len(r), flush=True)


def run(br, res):
    # 390 mobile
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    def go(st, wait=800):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(wait)

    go('today', 1500); scan(pg, 'today', res)
    go('live', 1000); scan(pg, 'live', res)
    go('skymap', 1000); scan(pg, 'skymap', res)
    go('catalog', 1000)
    scan(pg, 'catalog:objects', res)
    for t in ('const', 'deep', 'quiz'):
        pg.evaluate("(t)=>{ const b=document.querySelector('[data-cat-tab=\"'+t+'\"]'); if(b) b.click(); }", t)
        pg.wait_for_timeout(700)
        scan(pg, 'catalog:' + t, res)
    go('calendar', 1000); scan(pg, 'calendar', res)
    go('sites', 1000); scan(pg, 'sites', res)
    go('plan', 800); scan(pg, 'plan', res)
    go('board', 800); scan(pg, 'board', res)
    go('mysky', 800); scan(pg, 'mysky', res)
    go('learn', 1000)
    for t in ('curriculum', 'qna', 'history', 'lab'):
        pg.evaluate("(t)=>{ const b=document.querySelector('[data-learn-tab=\"'+t+'\"]'); if(b) b.click(); }", t)
        pg.wait_for_timeout(800)
        scan(pg, 'learn:' + t, res)
    go('guide', 800); scan(pg, 'guide', res)
    go('glossary', 800); scan(pg, 'glossary', res)
    go('science', 800); scan(pg, 'science', res)
    go('records', 800); scan(pg, 'records', res)
    go('news', 1000); scan(pg, 'news', res)
    go('spacearchive', 1000); scan(pg, 'spacearchive', res)
    go('notices', 800); scan(pg, 'notices', res)
    go('lab', 900)
    # 접힌 details 모두 열기
    pg.evaluate("()=>{ document.querySelectorAll('#lab details').forEach(d => d.open = true); }")
    pg.wait_for_timeout(300)
    for t in ('exposure', 'optics', 'magnitude'):
        pg.evaluate("(t)=>{ const b=document.querySelector('#labTab-'+t); if(b) b.click(); document.querySelectorAll('#lab details').forEach(d => d.open = true); }", t)
        pg.wait_for_timeout(700)
        scan(pg, 'lab:' + t + '(details open)', res)
    go('manual', 800); scan(pg, 'manual', res)
    go('mypage', 800); scan(pg, 'mypage', res)
    print('errors', errs[:2])
    ctx.close()

    # 1280 desktop
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in ('today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
               'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 1000)
        scan(pg, 'd1280:' + st, res)
    pg.evaluate("(s)=>{ location.hash='#lab'; }", 'lab'); pg.wait_for_timeout(600)
    pg.evaluate("()=>{ document.querySelectorAll('#lab details').forEach(d => d.open = true); }")
    for t in ('exposure', 'optics', 'magnitude'):
        pg.evaluate("(t)=>{ const b=document.querySelector('#labTab-'+t); if(b) b.click(); document.querySelectorAll('#lab details').forEach(d => d.open = true); }", t)
        pg.wait_for_timeout(700)
        scan(pg, 'd1280:lab:' + t, res)
    ctx.close()


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    res = {}
    try:
        run(br, res)
    finally:
        br.close()
    if SRV:
        SRV.shutdown()

(out_file := OUT / ('deep_%s.json' % TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== deep', TAG, 'pages with findings', len(res), 'total', sum(len(v) for v in res.values()))
for k, v in res.items():
    print(k, len(v), json.dumps(v[:8], ensure_ascii=False)[:600])
