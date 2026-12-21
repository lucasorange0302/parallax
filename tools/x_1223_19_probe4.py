#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.222 before 실측 탐침 4 — today 칸 숫자(.ms/.cc/.score-tier) 크기 시험 + plan lf-tick 44 시험 + 도감 clear-btn."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3223'); OUT.mkdir(parents=True, exist_ok=True)

TEST_CSS = """
.ms-date, .ms-pct { font-size: .70rem !important; }
.cc-val, .cc-h { font-size: .70rem !important; }
.score-tier { font-size: .72rem !important; }
@media (max-width: 820px) { .cc-val, .cc-h { font-size: .70rem !important; } }
@media (max-width: 560px) { .cc-val, .cc-h { font-size: .70rem !important; } }
.skc-sc, .skc-pct, .skc-pct.is-time, .skc-pct.is-none { font-size: .70rem !important; }
.skc-d { font-size: .76rem !important; }
@media (min-width: 700px) {
  .skc-sc, .skc-pct, .skc-pct.is-time, .skc-pct.is-none { font-size: .75rem !important; }
  .skc-d { font-size: .8rem !important; }
  .skc-moon { width: 26px; height: 26px !important; }
  .ms-date, .ms-pct { font-size: .74rem !important; }
  .cc-val, .cc-h { font-size: .74rem !important; }
}
.lf-scale-ticks { height: 44px !important; }
.lf-tick { width: 44px !important; height: 44px !important; }
.clear-btn { position: relative; }
.clear-btn::after { content: ''; position: absolute; inset: -9px; }
"""

MEAS = """(sel) => {
  const out=[]; for (const e of [...document.querySelectorAll(sel)].slice(0,40)) {
    const b=e.getBoundingClientRect(); const p=e.parentElement.getBoundingClientRect();
    out.push({t:(e.innerText||'').replace(/\\s+/g,' ').slice(0,16), w:Math.round(b.width), h:Math.round(b.height), sw:e.scrollWidth, cw:e.clientWidth,
      fs:getComputedStyle(e).fontSize, over: b.right>p.right+1||b.left<p.left-1});
  } return JSON.stringify(out);
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, path in [(360, 800, True, 'mobile.html'), (390, 844, True, 'mobile.html'), (768, 1024, False, 'desktop.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        res['%d' % w] = {}
        for tag in ('base', 'new'):
            if tag == 'new':
                pg.add_style_tag(content=TEST_CSS); pg.wait_for_timeout(500)
            res['%d' % w][tag] = {
                'ms': json.loads(pg.evaluate(MEAS, '.ms-cell .ms-date, .ms-cell .ms-pct')),
                'ccv': json.loads(pg.evaluate(MEAS, '.cc-val')),
                'cch': json.loads(pg.evaluate(MEAS, '.cc-h')),
                'st': json.loads(pg.evaluate(MEAS, '.score-tier')),
                'over': pg.evaluate("()=>Math.max(0,document.documentElement.scrollWidth-innerWidth)"),
            }
            if tag == 'base':
                pg.evaluate("()=>{ location.hash='#calendar'; }"); pg.wait_for_timeout(900)
            else:
                pg.evaluate("()=>{ location.hash='#calendar'; }"); pg.wait_for_timeout(900)
            res['%d' % w][tag]['skc'] = json.loads(pg.evaluate(MEAS, '.skc-day .skc-sc, .skc-day .skc-pct, .skc-day .skc-d'))
        if w in (390, 1280):
            pg.screenshot(path=str(OUT / ('afterfont_calendar_%d.png' % w)))
        # plan lf-tick
        pg.evaluate("()=>{ location.hash='#plan'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        res['%d' % w]['lf'] = json.loads(pg.evaluate(MEAS, '.lf-tick'))
        res['%d' % w]['lfc'] = json.loads(pg.evaluate("()=>JSON.stringify((()=>{const t=document.querySelector('.lf-scale-ticks'); const b=t.getBoundingClientRect(); return {w:Math.round(b.width),h:Math.round(b.height), sw:t.scrollWidth, cw:t.clientWidth};})())"))
        ctx.close()
    # catalog search clear button
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value='M42'; i.dispatchEvent(new Event('input',{bubbles:true})); }")
    pg.wait_for_timeout(700)
    res['clear'] = json.loads(pg.evaluate("""()=>{ const b=document.getElementById('searchClear'); if(!b) return 'null'; const r=b.getBoundingClientRect(); const cs=getComputedStyle(b); return JSON.stringify({hidden:b.hidden, w:Math.round(r.width), h:Math.round(r.height), x:Math.round(r.x), y:Math.round(r.y)}); }"""))
    pg.screenshot(path=str(OUT / 'before_catalog_search_390.png'))
    ctx.close()
    br.close()
pathlib.Path('/workspace/tools-out/probe_1223_19_4.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for w in ('360', '390', '768', '1280'):
    v = res[w]
    for tag in ('base', 'new'):
        d = v[tag]
        print(w, tag, 'over', d['over'],
              'ms', d['ms'][0]['fs'] if d['ms'] else '-', any(x['sw'] > x['cw'] + 1 for x in d['ms']),
              'ccv', (d['ccv'][0]['fs'] if d['ccv'] else '-'), any(x['sw'] > x['cw'] + 1 for x in d['ccv']),
              'cch', (d['cch'][0]['fs'] if d['cch'] else '-'), any(x['sw'] > x['cw'] + 1 for x in d['cch']),
              'st', (d['st'][0]['fs'] if d['st'] else '-'), any(x['sw'] > x['cw'] + 1 for x in d['st']),
              'skc', (d['skc'][0]['fs'] if d['skc'] else '-'), any(x['sw'] > x['cw'] + 1 or x['over'] for x in d['skc']),
              'hs', sorted(set(x['h'] for x in d['skc']))[:4])
    print('   lf-tick', [ (x['w'], x['h']) for x in v['lf'][:3]], 'ticks box', v['lfc'])
print('clear', res['clear'])
