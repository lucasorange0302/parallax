#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 before/after 실측 — ① 포인터 전용 조작 · ② placeholder 대비 · ③ 관측 원리 제목."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'before'
if MODE == 'before':
    BASE = 'https://parallax-kr.vercel.app'
    srv = None
else:
    srv, BASE = T.local_server()

OUT = pathlib.Path('/workspace/tmp/v3203_probe'); OUT.mkdir(parents=True, exist_ok=True)

PTR = r"""() => {
  const out = []; const seen = new Set();
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('*').forEach(e => {
    if (e.closest('[hidden]') || e.closest('svg')) return;
    const r = e.getBoundingClientRect(); if (r.width < 6 || r.height < 6) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (cs.cursor !== 'pointer') return;
    if (e.matches('button, a[href], input, select, textarea, summary, label, [role=button], [tabindex]')) return;
    if (e.closest('button, a[href], label, summary, [role=button], [tabindex]')) return;
    // 루트만 — 커서를 물려받은 자식은 세지 않는다
    let anc = e.parentElement, nested = false; while (anc && anc !== vis) { if (getComputedStyle(anc).cursor === 'pointer') { nested = true; break; } anc = anc.parentElement; }
    if (nested) return;
    const key = (e.className || e.tagName).toString().slice(0, 34) + '|' + (e.innerText || '').trim().slice(0, 18);
    if (seen.has(key)) return; seen.add(key);
    out.push({tag: e.tagName, cls: (e.className || '').toString().slice(0, 34), t: (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 24)});
  });
  return JSON.stringify(out);
}"""

PH = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('input[placeholder], textarea[placeholder]').forEach(e => {
    if (e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e, '::placeholder');
    const col = parse(cs.color) || parse(getComputedStyle(e).color);
    // 배경: 입력칸 자신 → 없으면 상위(카드) 배경
    let bg = parse(getComputedStyle(e).backgroundColor); let n = e.parentElement;
    while ((!bg || bg.a < 0.99) && n && n !== document.documentElement) { const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) bg = c.a >= 0.99 ? c : mix(c, bg || {r:5,g:7,b:15,a:1}); n = n.parentElement; }
    if (!bg) bg = {r:5,g:7,b:15,a:1};
    const cr = ratio(col.a < 1 ? mix(col, bg) : col, bg);
    out.push({id: e.id || e.className, cr: Math.round(cr*100)/100, col: cs.color,
      ph: (e.getAttribute('placeholder') || '').slice(0, 20)});
  });
  return JSON.stringify(out);
}"""

res = {'base': BASE, 'ptr': {}, 'ph': {}, 'title': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1900)
        for st in ['today', 'live', 'catalog', 'glossary', 'plan', 'board', 'mysky', 'learn', 'spacearchive']:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900 if st not in ('live', 'spacearchive') else 1300)
            rows = json.loads(pg.evaluate(PTR))
            if rows: res['ptr']['%d_%s' % (w, st)] = rows
            ph = json.loads(pg.evaluate(PH))
            for x in ph: res['ph']['%d_%s' % (w, x['id'])] = x
        pg.evaluate("() => { location.hash = '#science'; }"); pg.wait_for_timeout(900)
        t = pg.evaluate("() => { const h = [...document.querySelectorAll('#science h3, #science summary, #science .pr-title, #science [class*=prin]')].map(e => e.innerText.trim().replace(/\\s+/g,' ')).filter(Boolean); return JSON.stringify(h); }")
        res['title'][str(w)] = json.loads(t)
        ctx.close()
    br.close()
if srv: srv.shutdown()
(OUT / ('measure_%s.json' % MODE)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== ptr only (non-keyboard) ===')
for k, v in res['ptr'].items(): print(' ', k, len(v), [x['cls'] for x in v][:12])
print('=== placeholder contrast ===')
vals = {k: v['cr'] for k, v in res['ph'].items()}
print('  n=', len(vals), 'min=', min(vals.values()) if vals else None, 'below4.5=', [k for k, v in vals.items() if v < 4.5])
print('  all=', sorted(set(vals.values())))
print('=== science titles ===')
print(json.dumps(res['title']['390'], ensure_ascii=False)[:400])
