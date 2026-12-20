#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 실서버 — 20화면 접근성·위계 실측: 이름 없는 조작 · 이름 없는 입력칸 · alt · 제목 차례 · 더보기 메뉴."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/tmp/v3206'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({});
  const out = {noName: [], noLabel: [], noAlt: [], headings: [], names: []};
  const isVis = e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false;
    const cs = getComputedStyle(e); return cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05; };
  const accName = e => {
    const al = e.getAttribute('aria-label'); if (al && al.trim()) return al.trim();
    const lb = e.getAttribute('aria-labelledby'); if (lb) { const t = lb.split(/\s+/).map(id => (document.getElementById(id) || {}).innerText || '').join(' ').trim(); if (t) return t; }
    const t = (e.innerText || '').trim(); if (t) return t.slice(0, 30);
    const ti = e.getAttribute('title'); if (ti && ti.trim()) return ti.trim();
    const im = e.querySelector('img[alt]'); if (im && im.alt.trim()) return im.alt.trim();
    return '';
  };
  vis.querySelectorAll('button, a[href], [role=button], summary').forEach(e => {
    if (!isVis(e)) return;
    const n = accName(e);
    if (!n) out.noName.push({tag: e.tagName, id: e.id, cls: (e.className || '').toString().slice(0, 30), html: e.outerHTML.slice(0, 90)});
  });
  vis.querySelectorAll('input, select, textarea').forEach(e => {
    if (!isVis(e)) return;
    if (e.type === 'hidden') return;
    let name = e.getAttribute('aria-label') || '';
    if (!name) { const lb = e.getAttribute('aria-labelledby'); if (lb) name = lb.split(/\s+/).map(id => (document.getElementById(id) || {}).innerText || '').join(' '); }
    if (!name) { const l = e.closest('label'); if (l && (l.innerText || '').trim()) name = l.innerText.trim(); }
    if (!name && e.id) { const l = document.querySelector('label[for="' + e.id + '"]'); if (l && (l.innerText || '').trim()) name = l.innerText.trim(); }
    if (!name && e.getAttribute('title')) name = e.getAttribute('title');
    if (!name && e.getAttribute('placeholder')) name = 'PH:' + e.getAttribute('placeholder');
    if (!name) out.noLabel.push({tag: e.tagName, type: e.type, id: e.id, cls: (e.className || '').toString().slice(0, 30)});
    else if (name.startsWith('PH:')) out.noLabel.push({tag: e.tagName, type: e.type, id: e.id, cls: (e.className || '').toString().slice(0, 30), phOnly: true});
  });
  vis.querySelectorAll('img').forEach(e => {
    if (!isVis(e)) return;
    if (!e.hasAttribute('alt')) out.noAlt.push({src: (e.getAttribute('src') || '').slice(0, 60), cls: (e.className || '').toString().slice(0, 24)});
    else if (e.alt === '' && !e.getAttribute('aria-hidden') && !e.closest('button, a')) out.noAlt.push({emptyAlt: true, src: (e.getAttribute('src') || '').slice(0, 60), cls: (e.className || '').toString().slice(0, 24)});
  });
  vis.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(e => {
    if (!isVis(e)) return;
    out.headings.push(e.tagName + ':' + (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 26));
  });
  return JSON.stringify(out);
}"""

MENU = r"""() => {
  const m = document.querySelector('#moreMenu');
  if (!m) return JSON.stringify({none: true});
  const isVis = e => { const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false;
    const cs = getComputedStyle(e); return cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05; };
  const items = [...m.querySelectorAll('button, a, [role=menuitem]')].filter(isVis).map(e => {
    const r = e.getBoundingClientRect();
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const rr = e.getBoundingClientRect(); const cx = rr.left + rr.width / 2, cy = rr.top + rr.height / 2;
    const okp = x => !!x && (x === e || e.contains(x));
    let top = cy, bot = cy; for (let y = cy - 0.5; y > rr.top - 12; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = cy + 0.5; y < rr.bottom + 12; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
    const cs = getComputedStyle(e);
    return {t: (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 30), w: Math.round(r.width), h: Math.round(r.height), hitH: Math.round(bot - top), fs: Math.round(parseFloat(cs.fontSize) * 10) / 10, tag: e.tagName, role: e.getAttribute('role')};
  });
  const r = m.getBoundingClientRect();
  return JSON.stringify({id: m.id, w: Math.round(r.width), h: Math.round(r.height), items});
}"""

res = {'screens': {}, 'menu390': {}, 'menu1280': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(600 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1100)
        d = json.loads(pg.evaluate(JS))
        res['screens'][st] = d
        print('%-12s noName %d noLabel %d noAlt %d | h: %s' % (st, len(d.get('noName', [])), len(d.get('noLabel', [])), len(d.get('noAlt', [])), '>'.join(h.split(':')[0] for h in d.get('headings', [])[:8])), flush=True)
        for x in d.get('noName', [])[:6]: print('    N', json.dumps(x, ensure_ascii=False)[:150], flush=True)
        for x in d.get('noLabel', [])[:6]: print('    L', json.dumps(x, ensure_ascii=False)[:120], flush=True)
        for x in d.get('noAlt', [])[:4]: print('    A', json.dumps(x, ensure_ascii=False)[:120], flush=True)
    # more menu 390
    pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(500)
    pg.evaluate("() => { const e = document.querySelector('#btnMore, #tabMore'); if (e) e.click(); }"); pg.wait_for_timeout(600)
    res['menu390'] = json.loads(pg.evaluate(MENU))
    print('MENU390', json.dumps(res['menu390'], ensure_ascii=False)[:1500])
    ctx.close()
    # more menu 1280
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("() => { const e = document.querySelector('#btnMore'); if (e) e.click(); }"); pg.wait_for_timeout(600)
    res['menu1280'] = json.loads(pg.evaluate(MENU))
    print('MENU1280', json.dumps(res['menu1280'], ensure_ascii=False)[:1500])
    ctx.close()
    br.close()
(OUT / 'a11y_probe.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')
