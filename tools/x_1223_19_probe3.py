#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.222 before 실측 탐침 3 — 360 스크린샷 + 달력 칸 글자 크기 시험(주입) + live/calendar 360 레이아웃."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3223'); OUT.mkdir(parents=True, exist_ok=True)

CELL = """() => {
  const out=[]; const days=[...document.querySelectorAll('#skcGrid .skc-day')].slice(0,14);
  for (const d of days) {
    const r=d.getBoundingClientRect();
    const pcts=[...d.querySelectorAll('.skc-pct')].map(e=>{const b=e.getBoundingClientRect(); return {t:e.innerText, w:Math.round(b.width), sw:e.scrollWidth, fs:getComputedStyle(e).fontSize, lines:Math.round(b.height/parseFloat(getComputedStyle(e).lineHeight||1))};});
    const sc=d.querySelector('.skc-sc'); const sb=sc?sc.getBoundingClientRect():null;
    out.push({d:Math.round(r.width)+'x'+Math.round(r.height), sc:sb?Math.round(sb.width)+'/'+Math.round(sb.height)+' '+getComputedStyle(sc).fontSize:null, pcts});
  }
  return JSON.stringify(out);
}"""

res = {}
INJ = {
  'base': '',
  'm0.70': '.skc-sc,.skc-pct,.skc-pct.is-time,.skc-pct.is-none{font-size:.70rem!important} .skc-d{font-size:.76rem!important}',
  'm0.68': '.skc-sc,.skc-pct,.skc-pct.is-time,.skc-pct.is-none{font-size:.68rem!important}',
  'd0.75': '@media (min-width:700px){.skc-sc,.skc-pct,.skc-pct.is-time,.skc-pct.is-none{font-size:.75rem!important} .skc-d{font-size:.8rem!important} .skc-moon{width:26px;height:26px}}',
}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, path in [(360, 800, True, 'mobile.html'), (390, 844, True, 'mobile.html'), (768, 1024, False, 'desktop.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#calendar', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        res['%d' % w] = {}
        for name, css in INJ.items():
            if w < 700 and name == 'd0.75': continue
            if w >= 700 and name in ('m0.70', 'm0.68'): continue
            if css:
                pg.add_style_tag(content=css)
            pg.wait_for_timeout(350)
            cells = json.loads(pg.evaluate(CELL))
            over = pg.evaluate("()=>Math.max(0,document.documentElement.scrollWidth-innerWidth)")
            # cell internal overflow check
            bad = pg.evaluate("""()=>{ const out=[]; for (const d of [...document.querySelectorAll('#skcGrid .skc-day')]) { const dr=d.getBoundingClientRect();
                for (const e of d.querySelectorAll('.skc-pct,.skc-sc,.skc-d')) { const b=e.getBoundingClientRect(); if (b.right > dr.right-1 || b.left < dr.left+1) out.push(e.className+':'+e.innerText+' r'+Math.round(b.right)+'>'+Math.round(dr.right)); } } return JSON.stringify(out.slice(0,8)); }""")
            res['%d' % w][name] = {'cells': cells[:6], 'over': over, 'clip': json.loads(bad), 'errs': errs[:1]}
        if w in (360, 390):
            pg.screenshot(path=str(OUT / ('before_calendar_%d.png' % w)))
        ctx.close()
    # 360 screenshots of key screens
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for st in ['today', 'live', 'calendar', 'sites', 'guide', 'catalog']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1000 if st in ('live', 'sites', 'catalog') else 700)
        pg.screenshot(path=str(OUT / ('before_%s_360.png' % st)))
    ctx.close()
    br.close()
pathlib.Path('/workspace/tools-out/probe_1223_19_3.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for w, v in res.items():
    print('==', w)
    for name, d in v.items():
        print(' ', name, 'over', d['over'], 'clip', d['clip'][:3])
        print('    ', json.dumps(d['cells'][:3], ensure_ascii=False)[:500])
