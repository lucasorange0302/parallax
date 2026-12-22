#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.231 조사 3 — lab 빈 링크 · 명소 지도 마커 · 키보드 초점 · 기타."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

JS_LINK = r"""() => [...document.querySelectorAll('a')].map(a => {
  const r = a.getBoundingClientRect(); const cs = getComputedStyle(a);
  if (!r.width || !r.height || cs.display === 'none') return null;
  return {html: a.outerHTML.slice(0,220), w: Math.round(r.width), h: Math.round(r.height),
    vis: cs.visibility, op: cs.opacity, rect: [Math.round(r.x), Math.round(r.y)],
    txt: (a.innerText||'').trim().slice(0,20), aria: a.getAttribute('aria-label'), title: a.getAttribute('title'),
    svg: !!a.querySelector('svg'), label: a.closest('label') ? (a.closest('label').innerText||'').slice(0,20) : null};
}).filter(Boolean)"""

JS_MARK = r"""() => {
  const gs = [...document.querySelectorAll('#sitesMap g, .krmap g, svg g')].filter(g => g.getAttribute('role')==='button' || g.hasAttribute('tabindex') || g.dataset.site || g.dataset.id);
  return gs.slice(0, 40).map(g => {
    const r = g.getBoundingClientRect();
    return {html: g.outerHTML.slice(0, 500), w: Math.round(r.width), h: Math.round(r.height), cls: String(g.getAttribute('class')||'').slice(0,30)};
  });
}"""

JS_FOCUS = r"""() => {
  const els = [...document.querySelectorAll('section[data-view]:not([hidden]) button, section[data-view]:not([hidden]) a[href], section[data-view]:not([hidden]) input, section[data-view]:not([hidden]) select, section[data-view]:not([hidden]) textarea, section[data-view]:not([hidden]) summary, section[data-view]:not([hidden]) [tabindex]')]
    .filter(e => { const r=e.getBoundingClientRect(); return r.width && r.height && !e.closest('[hidden]') && getComputedStyle(e).visibility !== 'hidden'; });
  return els.length;
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # lab links at 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    links = pg.evaluate(JS_LINK)
    print('== 390 lab links', len(links))
    for l in links:
        if not l['txt'] or l['w'] >= 40:
            print('  ', l)
    # open lab details + tabs to find the A
    pg.evaluate("()=>{ document.querySelectorAll('#lab details').forEach(d => d.open = true); }")
    for t in ('exposure', 'optics', 'magnitude'):
        pg.evaluate("(t)=>{ const b=document.querySelector('#labTab-'+t); if(b) b.click(); document.querySelectorAll('#lab details').forEach(d=>d.open=true); }", t)
        pg.wait_for_timeout(500)
        links = pg.evaluate(JS_LINK)
        cand = [l for l in links if not l['txt'] and not l['aria'] and not l['title'] and l['w'] >= 40]
        if cand: print('TAB', t, cand[:4])
    ctx.close()

    # sites map 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    marks = pg.evaluate(JS_MARK)
    print('== 390 sites map marks', len(marks))
    for m in marks[:4]: print('  ', m)
    ctx.close()

    # keyboard focus: walk all focusable on a few screens at 1280 and check focus outline visible
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    for st in ['today', 'calendar', 'sites', 'live', 'manual']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(900)
        # programmatically focus each focusable and read outline
        res = pg.evaluate("""() => {
          const out = [];
          const els = [...document.querySelectorAll('section[data-view]:not([hidden]) button, section[data-view]:not([hidden]) a[href], section[data-view]:not([hidden]) input:not([type=hidden]), section[data-view]:not([hidden]) select, section[data-view]:not([hidden]) summary, section[data-view]:not([hidden]) [tabindex]')];
          for (const e of els) {
            if (e.closest('[hidden]')) continue;
            const r = e.getBoundingClientRect(); if (!r.width || !r.height) continue;
            const cs = getComputedStyle(e); if (cs.visibility==='hidden'||cs.display==='none') continue;
            if (e.disabled) continue;
            e.focus({preventScroll:true});
            const fs = getComputedStyle(e);
            const hasOutline = fs.outlineStyle !== 'none' && parseFloat(fs.outlineWidth) > 0;
            const hasShadow = fs.boxShadow && fs.boxShadow !== 'none';
            const matches = e.matches(':focus-visible');
            if (!hasOutline && !hasShadow) out.push({tag:e.tagName, id:e.id, cls:String(e.className).slice(0,30), txt:(e.innerText||e.getAttribute('aria-label')||e.title||'').trim().slice(0,16), fv:matches});
          }
          return JSON.stringify(out.slice(0,15));
        }""")
        print('== focus', st, res[:700])
    ctx.close()
    br.close()
