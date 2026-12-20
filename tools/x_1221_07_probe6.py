#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 — 필터 칩 묶음 · 토글 aria-pressed · 그룹 이름 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const shown = el => { if (el.closest('[hidden]')) return false; const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(el); return cs.display !== 'none' && cs.visibility !== 'hidden'; };
  const out=[];
  // 버튼/링크를 3개 이상 가진 묶음 중 role·aria-label 없는 것
  vis.querySelectorAll('div, nav, ul, section').forEach(el=>{
    if(!shown(el)) return;
    const kids=[...el.children].filter(shown);
    const ctl=kids.filter(k=>k.matches('button, a, [role=button], [role=tab]') || k.querySelector(':scope > button, :scope > a'));
    if(ctl.length>=3 && kids.length<=ctl.length+2 && ctl.length>=kids.length*0.6){
      if(!el.hasAttribute('role') && !el.hasAttribute('aria-label') && !el.hasAttribute('aria-labelledby')){
        out.push({cls:(el.className||el.tagName).toString().slice(0,36), n:ctl.length, first:(ctl[0].innerText||'').replace(/\s+/g,' ').trim().slice(0,14)});
      }
    }
  });
  // aria-pressed 없는 토글 후보(.chip 등) — aria-selected 로 쓰는 건 제외
  const toggles=[...vis.querySelectorAll('.chip')].filter(shown).map(c=>({p:c.getAttribute('aria-pressed'), sel:c.getAttribute('aria-selected'), role:c.getAttribute('role')}));
  return JSON.stringify({groups: out, chips: toggles});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    bag = {}
    chipstats = {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
        d = json.loads(pg.evaluate(JS))
        for g in d['groups']:
            k = json.dumps(g, ensure_ascii=False)
            bag.setdefault(k, []).append(st)
        cs = d['chips']
        if cs:
            np = sum(1 for c in cs if c['p'] is None and c['sel'] is None)
            chipstats[st] = [len(cs), np, cs[0]]
    print('UNLABELED CONTROL GROUPS', len(bag))
    for k, v in bag.items(): print('  ', list(dict.fromkeys(v))[:3], k.encode('utf-8','replace').decode('utf-8')[:150])
    print('CHIPS', json.dumps(chipstats, ensure_ascii=False).encode('utf-8','replace').decode('utf-8')[:800])
    ctx.close()
    br.close()
