#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = 'https://parallax-kr.vercel.app'
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('input, select, textarea').forEach(el => {
    if (el.type === 'checkbox' || el.type === 'radio' || el.type === 'range' || el.type === 'hidden' || el.type === 'file') return;
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    const fs = parseFloat(cs.fontSize);
    const lab = (el.id && document.querySelector('label[for="' + el.id + '"]')) || el.closest('label');
    const name = (el.getAttribute('aria-label') || el.placeholder || (lab ? lab.innerText : '') || '').trim().replace(/\s+/g, ' ').slice(0, 24);
    out.push({id: el.id, tag: el.tagName, type: el.type||'', fs: Math.round(fs*100)/100, cls: (el.className||'').toString().slice(0,26), name});
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    all_small = []
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(600)
        rows = json.loads(pg.evaluate(JS))
        small = [r for r in rows if r['fs'] < 16]
        if small:
            print('==', st, 'inputs', len(rows), 'under16', len(small))
            for r in small[:12]: print('   ', json.dumps(r, ensure_ascii=False))
        all_small += [{**r, 'st': st} for r in small]
    print('TOTAL under16:', len(all_small))
    pathlib.Path('/workspace/tmp/v3207/zoom_3206.json').write_text(json.dumps(all_small, ensure_ascii=False, indent=1), encoding='utf-8')
    ctx.close(); br.close()
