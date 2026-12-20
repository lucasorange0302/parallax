#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '{}';
  const small = [], unnamed = [];
  vis.querySelectorAll('button, a[href], input, select, textarea, [role=button], summary').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.pointerEvents === 'none') return;
    const tag = el.tagName; const cls = (el.className || '').toString().slice(0, 34);
    const t = (el.innerText || el.getAttribute('aria-label') || el.placeholder || '').trim().replace(/\s+/g, ' ').slice(0, 22);
    const inline = tag === 'A' && !cls.match(/btn|chip|tab|card|item|link-btn|mini|dd-go|aim|mn-|sa-|nt-|bd-|ms-|rec-|lic-/);
    if (!inline && r.height < 32 && tag !== 'INPUT') small.push({tag, cls, h: Math.round(r.height), w: Math.round(r.width), t});
    const name = (el.getAttribute('aria-label') || el.innerText || el.getAttribute('title') || el.value || el.placeholder || '').trim();
    if (!name && !(el.id && document.querySelector('label[for="' + el.id + '"]'))) unnamed.push({tag, cls, type: el.type||'', id: el.id});
  });
  return JSON.stringify({small: small.slice(0,14), unnamed: unnamed.slice(0,8)});
}"""
out = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(600)
        out[st] = json.loads(pg.evaluate(JS))
    ctx.close(); br.close()
pathlib.Path('/workspace/tmp/v3207/targets_3206.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
for st,v in out.items():
    if v.get('small') or v.get('unnamed'):
        print('==', st, 'small', len(v['small']), 'unnamed', len(v['unnamed']))
        for s in v['small'][:8]: print('   ', json.dumps(s, ensure_ascii=False))
        for s in v['unnamed'][:4]: print('   U', json.dumps(s, ensure_ascii=False))
