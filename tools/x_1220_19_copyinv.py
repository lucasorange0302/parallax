#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 안내 문구 전수 목록 — 수정 후보 찾기."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
J = lambda x: json.loads(x) if isinstance(x, str) else x
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    rows = []
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(600 if st not in ('live','skymap','sites','spacearchive','news','board') else 1000)
        items = J(pg.evaluate("""()=>{
          const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
          const out=[];
          vis.querySelectorAll('p, li, dd, figcaption, .section-sub, .panel-foot, .panel-note, .fresh-note, .ms-note, .calc-explain, .region-hint, .site-note, .field-hint, .hint, small').forEach(e=>{
            if(e.closest('[hidden]') || e.closest('svg')) return;
            const r=e.getBoundingClientRect(); if(r.width<10||r.height<2) return;
            if(e.closest('button, a, .section-head, .hub-tabs, .chip-row, .site-card, .obj-card, .news-card, .ms-card, .nt-card, table')) return;
            const t=(e.innerText||'').replace(/\\s+/g,' ').trim();
            if(t.length < 70) return;
            out.push({tag:e.tagName, cls:(e.className||'').toString().slice(0,26), len:t.length, t});
          });
          return JSON.stringify(out);
        }"""))
        for it in items:
            rows.append({'st': st, **it})
    # dedupe by text
    seen = {}
    for r in rows:
        if r['t'] not in seen: seen[r['t']] = r
    print('TOTAL unique long', len(seen))
    for t, r in sorted(seen.items(), key=lambda x: -x[1]['len']):
        print('%4d [%s] %s.%s :: %s' % (r['len'], r['st'], r['tag'], r['cls'], t[:260]), flush=True)
    ctx.close()
    br.close()
print('DONE')
