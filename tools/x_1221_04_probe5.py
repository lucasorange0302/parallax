#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 후보 탐색 5 — 머리말(상단 바)·하단 탭 바·떠 있는 버튼 등 section 밖 작은 조작 전수 (360/390/768/1024/1280)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
out = {}
SMALL = r"""() => {
  const out = [];
  document.querySelectorAll('header *, #tabBar *, #toTop, #cookieFloat, .app-side *, .more-menu *, .skip-link').forEach(el => {
    if (el.closest('[hidden]')) return;
    if (!el.matches('button, a[href], [role=button], summary, input, select, [tabindex]')) return;
    if (el.closest('.skip-link')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (r.height >= 43.5 && r.width >= 43.5) return;
    let op = 1, n = el; while (n && n !== document.body) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) return;
    out.push({zone: el.closest('#tabBar') ? 'tabBar' : el.closest('.app-side') ? 'side' : el.id === 'cookieFloat' || el.closest('#cookieFloat') ? 'float' : el.closest('.more-menu') ? 'more' : el.id === 'toTop' ? 'toTop' : 'header', tag: el.tagName, cls: (el.className || '').toString().slice(0, 36), id: el.id || '', w: Math.round(r.width), h: Math.round(r.height), t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 18)});
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, dev in [(360, 800, True, '360'), (390, 844, True, '390'), (768, 1024, False, '768'), (1024, 768, False, '1024'), (1280, 800, False, '1280')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        agg = {}
        for x in json.loads(pg.evaluate(SMALL)):
            k = (x['zone'], x['tag'], x['cls'], x['id'], x['t'][:10])
            if k not in agg: agg[k] = x
        # 더보기 메뉴 연 뒤
        try:
            pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }"); pg.wait_for_timeout(500)
            for x in json.loads(pg.evaluate(SMALL)):
                k = (x['zone'], x['tag'], x['cls'], x['id'], x['t'][:10])
                if k not in agg: agg[k] = x
        except Exception as e: pass
        out[dev] = list(agg.values())
        ctx.close()
    br.close()
pathlib.Path('/workspace/tools-out/probe5_v3217.json').write_text(json.dumps(out, ensure_ascii=True, indent=1), encoding='utf-8')
import sys as _s
def _p(x): _s.stdout.write(x.encode('utf-8','replace').decode('utf-8')+'\n')
for dev in ('360','390','768','1024','1280'):
    _p('===== CHROME ' + dev + ' : ' + str(len(out[dev])))
    for x in sorted(out[dev], key=lambda x:(x['zone'], x['h'], x['w'])):
        _p('  %-6s h=%-3d w=%-3d %-8s %-30s #%-16s %s' % (x['zone'], x['h'], x['w'], x['tag'], x['cls'][:30], x['id'][:16], x['t'][:18]))
