#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 후보 탐색 3 — 실서버 v3.216 남은 작은 조작(<44px) 전수 · 탭 키보드(←/→/Home/End) · 숫자 정렬 tabular-nums."""
import json, pathlib, sys, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
out = {}

SMALL_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('button, a[href], [role=button], summary, input, select, textarea, label.check-inline, label.check-item, [tabindex]').forEach(el => {
    if (el.closest('[hidden]')) return;
    if (el.tagName === 'A' && el.closest('p, li, .section-sub, .site-warn-note, .mn-lic, .krmap-foot')) return; // 문장 속 링크
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    // 조상이 opacity 0(숨김 패널)면 제외
    let op = 1, n = el; while (n && n !== document.body) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) return;
    if (el.matches('input[type=checkbox], input[type=radio]')) return;
    if (r.height >= 43.5 && r.width >= 43.5) return;
    if (el.querySelector('[role=tab]') ) return;
    out.push({tag: el.tagName, type: el.type || '', cls: (el.className || '').toString().slice(0, 40), id: el.id || '', w: Math.round(r.width), h: Math.round(r.height), fs: Math.round(parseFloat(cs.fontSize) * 10) / 10, t: (el.innerText || el.getAttribute('aria-label') || el.getAttribute('placeholder') || '').replace(/\s+/g, ' ').trim().slice(0, 22)});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, dev in [(360, 800, True, '360'), (390, 844, True, '390'), (768, 1024, False, '768'), (1024, 768, False, '1024'), (1280, 800, False, '1280')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        agg = {}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'sites', 'news', 'spacearchive') else 1100)
            if st == 'live':
                pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(450)
            for x in json.loads(pg.evaluate(SMALL_JS)):
                k = (x['tag'], x['cls'], x['id'], x['t'][:14])
                if k not in agg: agg[k] = {**x, 'st': [st]}
                elif st not in agg[k]['st']: agg[k]['st'].append(st)
            if st == 'live':
                pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(200)
        out[dev] = list(agg.values())
        ctx.close()
        print('SMALL', dev, len(out[dev]), flush=True)

    # 탭 키보드 — 각 탭 묶음에서 첫 탭 초점 후 ArrowRight → focus/선택 이동?
    KEY = {}
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    def keytest(name, st, tabsel, sel_attr='aria-selected'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st); pg.wait_for_timeout(900)
        first = pg.evaluate("""(sel)=>{ const t=[...document.querySelectorAll(sel)].filter(e=>!e.closest('[hidden]') && e.getBoundingClientRect().width>2); if(!t.length) return null; t[0].setAttribute('data-kprobe','1'); t[0].focus(); return {n:t.length, id:t[0].id||'', cls:(t[0].className||'').toString().slice(0,26), focused:document.activeElement===t[0]}; }""", tabsel)
        if not first: KEY[name] = None; return
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(300)
        after = pg.evaluate("""(sel)=>{ const a=document.activeElement; const tabs=[...document.querySelectorAll(sel)].filter(e=>!e.closest('[hidden]') && e.getBoundingClientRect().width>2); const idx=tabs.indexOf(a); return {tag:a.tagName, id:a.id||'', cls:(a.className||'').toString().slice(0,26), idx, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,18), sel: a.getAttribute('aria-selected'), expanded: a.getAttribute('aria-expanded'), pressed: a.getAttribute('aria-pressed')}; }""", tabsel)
        pg.keyboard.press('Home'); pg.wait_for_timeout(200)
        home = pg.evaluate("()=>{ const a=document.activeElement; return {id:a.id||'', idx:[...document.querySelectorAll('[data-kprobe]')].indexOf(a)}; }")
        # 정리
        pg.evaluate("()=>{ document.querySelectorAll('[data-kprobe]').forEach(e=>e.removeAttribute('data-kprobe')); }")
        KEY[name] = {'first': first, 'after_right': after}
    keytest('cat-tab', 'catalog', '.cat-tab')
    keytest('learn-tab', 'learn', '.learn-tab')
    keytest('lab-tab', 'lab', '.lab-tab')
    keytest('mp-tab', 'mypage', '[data-mp-tab]')
    keytest('hub-tab', 'calendar', '#calendar').__class__
    keytest('hub-tab-plan', 'sites', '.hub-panel.is-active').__class__
    keytest('tier-tab', 'today', '.tier-tab')
    out['keys'] = KEY
    # tablist aria-label 있나
    out['tablists'] = pg.evaluate("""()=>[...document.querySelectorAll('[role=tablist]')].filter(e=>!e.closest('[hidden]')).map(e=>({cls:(e.className||'').toString().slice(0,26), id:e.id||'', label:e.getAttribute('aria-label')||''}))""")
    ctx.close()

    # 숫자 정렬 — tabular-nums 가 적용된 곳과 안 된 숫자 많은 곳
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    TN = {}
    for st in ['today', 'calendar', 'catalog', 'sites', 'plan', 'records', 'live']:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(800)
        r = pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const tn=[], no=[]; const seen=new Set();
          vis.querySelectorAll('td, th, .num, .cc-val, .cc-h, .cc-sc, .hour-obj, .top3-item, .stat, .ev-date, .site-elev, .site-bortle, .bd-meta, .nt-date, .krl-item, time, .tnum, .score, .index').forEach(el => { if (el.closest('[hidden]')) return; const cs=getComputedStyle(el); const k=(el.className||el.tagName).toString().slice(0,22); const v=cs.fontVariantNumeric; if (seen.has(k+v)) return; seen.add(k+v); if (/tnum|tabular/.test(v)) tn.push(k); else no.push(k); });
          return {tn, no}; }""")
        TN[st] = r
    out['tabular'] = TN
    ctx.close()
    br.close()

pathlib.Path('/workspace/tools-out/probe3_v3217.json').write_text(json.dumps(out, ensure_ascii=True, indent=1), encoding='utf-8')
import sys as _s
def _p(x): _s.stdout.write(x.encode('utf-8', 'replace').decode('utf-8') + '\n')
for dev in ('360', '390', '768', '1024', '1280'):
    arr = out[dev]
    _p('===== SMALL ' + dev + ' : ' + str(len(arr)))
    for x in sorted(arr, key=lambda x: (x['h'], x['w'])):
        _p('  h=%-3d w=%-3d fs=%-5s %-11s %-34s #%-14s %-20s [%s]' % (x['h'], x['w'], x['fs'], x['tag'], x['cls'][:34], x['id'][:14], x['t'][:20], ','.join(x['st'][:3])))
_p('===== KEYS')
for k, v in out['keys'].items(): _p('  %-14s %s' % (k, json.dumps(v, ensure_ascii=False)[:270]))
_p('===== TABLISTS ' + json.dumps(out['tablists'], ensure_ascii=False)[:700])
_p('===== TABULAR')
for k, v in out['tabular'].items(): _p('  %-10s tn=%s no=%s' % (k, json.dumps(v['tn'], ensure_ascii=False)[:200], json.dumps(v['no'], ensure_ascii=False)[:300]))
