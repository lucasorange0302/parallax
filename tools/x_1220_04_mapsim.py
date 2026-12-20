#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 실서버 — 지도 마커를 '가까운 중심' 규칙으로 바꿨을 때의 누름 넓이 시뮬레이션(층 전환)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = 'https://parallax-kr.vercel.app'
JS = r"""(R) => {
  const svg = document.querySelector('#krMap');
  const pts = [...svg.querySelectorAll('.kr-pt')].filter(g => {
    if (g.getClientRects().length === 0) return false;
    const grp = g.parentNode; if (getComputedStyle(grp).display === 'none') return false;
    return true;
  }).map(g => { const r = g.querySelector('.kr-dot').getBoundingClientRect(); return {g, x: r.left + r.width/2, y: r.top + r.height/2, key: g.getAttribute('data-kr')}; });
  const area = new Map(pts.map(p => [p.key, 0]));
  for (const q of pts) {
    for (let dx = -R; dx <= R; dx++) for (let dy = -R; dy <= R; dy++) {
      if (dx*dx + dy*dy > R*R) continue;
      const x = q.x + dx, y = q.y + dy;
      if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) continue;
      let best = null, bd = 1e9;
      for (const p of pts) { const d = Math.hypot(p.x - x, p.y - y); if (d < bd) { bd = d; best = p; } }
      if (best === q) area.set(q.key, area.get(q.key) + 1);   // tie → earlier in list wins; fine
    }
  }
  const rows = pts.map(p => ({key: p.key, name: p.g.getAttribute('aria-label').split(' — ')[0], dia: Math.round(2*Math.sqrt(area.get(p.key)/Math.PI)*10)/10}));
  rows.sort((a,b) => a.dia - b.dia);
  return JSON.stringify({n: rows.length, under24: rows.filter(r => r.dia < 24).length, under20: rows.filter(r => r.dia < 20).length,
    min: rows.slice(0,5).map(r => r.dia + ':' + r.name), max: rows[rows.length-1].dia});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(360,800,True),(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#sites', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1700)
        pg.evaluate("() => { const m = document.querySelector('#krMap'); if (m) m.scrollIntoView({block: 'center', behavior: 'instant'}); }")
        pg.wait_for_timeout(300)
        for layer in ['region','site','both']:
            pg.evaluate("(l) => { const b = document.querySelector('[data-kr-layer=\"' + l + '\"]'); if (b) b.click(); }", layer)
            pg.wait_for_timeout(350)
            for R in [13, 16, 18, 20]:
                d = json.loads(pg.evaluate(JS, R))
                print(w, layer, 'R=%d' % R, json.dumps(d, ensure_ascii=False))
        ctx.close()
    br.close()
