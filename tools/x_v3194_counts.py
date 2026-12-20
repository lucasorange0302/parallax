#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    out = {}
    pg.evaluate("() => { location.hash = '#glossary'; }"); pg.wait_for_timeout(900)
    out['glossary'] = pg.evaluate("() => document.querySelectorAll('#glossary summary, #glossary details').length")
    out['glossary_text'] = pg.evaluate("() => { const v=document.querySelector('#glossary .section-head'); return v ? v.innerText.replace(/\\s+/g,' ').slice(0,200) : ''; }")
    pg.evaluate("() => { location.hash = '#records'; }"); pg.wait_for_timeout(900)
    out['records_heads'] = pg.evaluate("() => [...document.querySelectorAll('#records .rec-head')].filter(e=>e.getBoundingClientRect().height>0).length")
    out['records_texts'] = pg.evaluate("() => [...document.querySelectorAll('#records .rec-chip')].map(e=>e.innerText.trim())")
    out['records_head'] = pg.evaluate("() => { const v=document.querySelector('#records .section-sub, #records .section-head'); return v? v.innerText.replace(/\\s+/g,' ').slice(0,200):''; }")
    pg.evaluate("() => { location.hash = '#learn'; }"); pg.wait_for_timeout(900)
    out['learn_units'] = pg.evaluate("() => document.querySelectorAll('#learn .learn-unit-head').length")
    out['learn_head'] = pg.evaluate("() => { const v=document.querySelector('#learn .section-sub, #learn .section-head'); return v? v.innerText.replace(/\\s+/g,' ').slice(0,200):''; }")
    pg.evaluate("() => { location.hash = '#spacearchive'; }"); pg.wait_for_timeout(1200)
    out['sa_text'] = pg.evaluate("() => { const v=document.querySelector('#spacearchive'); const t=v.innerText; const m=t.match(/[^\\n]{0,40}10,000장[^\\n]{0,40}/g); return m ? m.slice(0,3) : []; }")
    pg.evaluate("() => { location.hash = '#news'; }"); pg.wait_for_timeout(1200)
    out['news_text'] = pg.evaluate("() => { const v=document.querySelector('#news'); const m=v.innerText.match(/[^\\n]{0,40}기사[^\\n]{0,40}/g); return m ? m.slice(0,4) : []; }")
    pg.evaluate("() => { location.hash = '#manual'; }"); pg.wait_for_timeout(900)
    out['manual_guide_lines'] = pg.evaluate("() => { const v=document.querySelector('#manual'); return document.querySelectorAll('.mn-cats .mn-row').length; }")
    print(json.dumps(out, ensure_ascii=False, indent=1)[:3000])
    ctx.close(); br.close(); srv.shutdown()
