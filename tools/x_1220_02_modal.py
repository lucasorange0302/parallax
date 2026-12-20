#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 — 겹침 창 전수 측정(390·1280): 안쪽 가로 넘침·잘림·작은 누름 면·빈 링크·머리 구조."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

MEASURE = r"""(sel) => {
  const dlg = document.querySelector(sel);
  if (!dlg || !dlg.getClientRects().length) return JSON.stringify({open: false});
  const de = document.documentElement;
  const out = {open: true, over: Math.max(0, de.scrollWidth - de.clientWidth), dlgOver: 0, clip: [], tiny: [], emptyA: [], head: []};
  const root = dlg;
  const rr = root.getBoundingClientRect();
  out.box = {w: Math.round(rr.width), h: Math.round(rr.height), top: Math.round(rr.top), bottom: Math.round(rr.bottom)};
  root.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]') || el.closest('svg')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    if (r.right > window.innerWidth + 1 || r.left < -1) out.dlgOver += 0;
    if (el.children.length === 0 && (el.innerText || '').trim()) {
      if ((cs.overflowY === 'hidden' || cs.overflowY === 'clip' || cs.overflow === 'hidden' || cs.overflow === 'clip') && el.scrollHeight > el.clientHeight + 1)
        out.clip.push({cls: (el.className || el.tagName).toString().slice(0,30), t: el.innerText.trim().slice(0,24), sh: el.scrollHeight, ch: el.clientHeight});
      if ((cs.overflowX === 'hidden' || cs.overflowX === 'clip') && el.scrollWidth > el.clientWidth + 1 && cs.textOverflow !== 'ellipsis')
        out.clip.push({k:'x', cls: (el.className || el.tagName).toString().slice(0,30), t: el.innerText.trim().slice(0,24), sw: el.scrollWidth, cw: el.clientWidth});
    }
    if (el.matches('button, a[href], [role=button], summary')) {
      const t = (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || '').trim();
      if (!t) out.emptyA.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,30), html: el.outerHTML.slice(0,120)});
      if (r.width < 24 || r.height < 24) out.tiny.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,30), w: Math.round(r.width), h: Math.round(r.height), t: t.slice(0,20)});
    }
    if (el.matches('h1,h2,h3,h4')) out.head.push(el.tagName + ':' + (el.innerText || '').trim().slice(0, 30));
  });
  out.head = out.head.slice(0, 12);
  // 스크롤 가능한 조상 안의 내용 높이
  const sc = root.querySelector('.modal-card, .bd-card, .ms-card, drawer-card');
  if (sc) { const sr = sc.getBoundingClientRect(); out.card = {w: Math.round(sr.width), h: Math.round(sr.height), scrollH: sc.scrollHeight, clientH: sc.clientHeight}; }
  return JSON.stringify(out);
}"""

JOBS = [
    ('detail_today', '#today', "() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }", '#modal'),
    ('nightcard', '#today', "() => { const e = document.querySelector('#btnNightCard'); if (e) e.click(); }", '#nightCardModal'),
    ('news', '#news', "() => { const e = document.querySelector('.news-card'); if (e) e.click(); }", '#newsModal'),
    ('license', '#manual', "() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }", '#licOverlay'),
    ('auth', '#mypage', "() => { const e = document.querySelector('#mypage [data-au-in]'); if (e) e.click(); }", '#authModal'),
    ('boardpost', '#board', "() => { const e = document.querySelector('.bd-post'); if (e) e.click(); }", '#bdModal'),
    ('myskyphoto', '#mysky', "() => { const e = document.querySelector('.ms-card'); if (e) e.click(); }", '#msModal'),
    ('share', '#today', "() => { const e = document.querySelector('#moreMenu [data-open=\"share\"]'); if (e) e.click(); }", '.bwshare'),
    ('feedback', '#today', "() => { const e = document.querySelector('#moreMenu [data-open=\"feedback\"]'); if (e) e.click(); }", '#feedbackDrawer'),
    ('ai', '#today', "() => { const e = document.querySelector('#moreMenu [data-open=\"ai\"]'); if (e) e.click(); }", '#aiDrawer'),
]

rep = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        for name, st, opener, sel in JOBS:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', st, viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1700)
            try:
                if name == 'news':
                    try: pg.wait_for_selector('.news-card', timeout=7000)
                    except Exception: pass
                    pg.wait_for_timeout(400)
                if name in ('share', 'feedback', 'ai'):
                    pg.evaluate("() => { const b = document.querySelector('#btnMore'); if (b) b.click(); }")
                    pg.wait_for_timeout(500)
                pg.evaluate(opener)
                pg.wait_for_timeout(1100)
                d = json.loads(pg.evaluate(MEASURE, sel))
                d['errs'] = errs[:2]
                rep['%d_%s' % (w, name)] = d
                print(w, name, json.dumps({k: v for k, v in d.items() if k not in ('head',)}, ensure_ascii=False)[:400], flush=True)
                if name == 'detail_today':
                    # 대표 천체 상세 — 머리/구조
                    print('   head:', d.get('head'))
            except Exception as e:
                rep['%d_%s' % (w, name)] = {'err': str(e)[:160]}
                print(w, name, 'ERR', str(e)[:160], flush=True)
            ctx.close()
    # lab empty link + guide anchor
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    lk = pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('section[data-view]:not([hidden]) a')].filter(a => !(a.innerText||'').trim()).map(a => ({html: a.outerHTML.slice(0, 260), r: (() => { const r = a.getBoundingClientRect(); return {x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height)}; })()})))""")
    print('LAB empty links', lk)
    ctx.close()
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#guide', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    g = pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('section[data-view]:not([hidden]) a')].filter(a => (a.innerText||'').includes('「오늘 밤」')).slice(0,4).map(a => ({html: a.outerHTML.slice(0, 200), rects: [...a.getClientRects()].map(r => ({x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height)}))})))""")
    print('GUIDE anchors', g)
    ctx.close()
    br.close()
pathlib.Path('/workspace/tmp/v3205/modal.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')
