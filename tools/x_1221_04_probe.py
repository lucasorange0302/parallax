#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 후보 탐색 — 모달 초점 복귀·초점 가둠 · 카드 hover · 제목 고아 글자 · 긴 문구 · 클릭 가능한 비버튼."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
out = {}

HEAD_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const rows = [];
  vis.querySelectorAll('h1, h2, h3, .section-head h2, .card-title, .panel-title').forEach(h => {
    if (h.closest('[hidden]')) return;
    const r = h.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(h); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    const t = (h.innerText || '').replace(/\s+/g, ' ').trim(); if (!t) return;
    // 마지막 줄에 글자 1~2개만 남는지: Range 로 글자 줄 확인
    const range = document.createRange(); const node = h.lastChild;
    let lines = 1, last = '';
    if (node && node.nodeType === 3) {
      const tn = node.nodeValue || ''; range.selectNodeContents(h);
      const rects = [...range.getClientRects()].filter(x => x.width > 1);
      const tops = [...new Set(rects.map(x => Math.round(x.top)))];
      lines = tops.length;
    }
    const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.3;
    const oneLine = r.height < lh * 1.6;
    rows.push({tag: h.tagName, cls: (h.className || '').toString().slice(0, 30), t: t.slice(0, 44), fs: Math.round(parseFloat(cs.fontSize) * 10) / 10, lh: Math.round(lh), h: Math.round(r.height), lines, one: oneLine, w: t.split(' ').pop().length});
  });
  return JSON.stringify(rows);
}"""

COPY_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const rows = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').replace(/\s+/g, ' ').trim(); if (txt.length < 38) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    if (el.closest('.notice-body, .news-body, .bd-body, article')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    seen.add(el);
    const full = (el.innerText || txt).replace(/\s+/g, ' ').trim();
    rows.push({cls: (el.className || el.tagName).toString().slice(0, 26), id: el.id || '', len: full.length, t: full.slice(0, 120)});
  }
  return JSON.stringify(rows);
}"""

CLICKY_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]') || el.closest('svg')) return;
    const cs = getComputedStyle(el); if (cs.cursor !== 'pointer') return;
    if (el.matches('button, a[href], summary, input, select, textarea, label, [role=button], [role=tab]')) return;
    if (el.hasAttribute('tabindex')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    // 부모가 이미 같은 역할이면 건너뜀
    const p = el.parentElement; if (p && p.closest('button, a[href], [role=button], [tabindex], label')) return;
    out.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 34), id: el.id || '', t: (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 24), w: Math.round(r.width), h: Math.round(r.height)});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) 390 전 화면: 제목·카피·클릭 가능한 비버튼
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    heads, copy, clicky = {}, {}, {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'sites', 'news', 'spacearchive', 'spacearchive') else 1100)
        for x in json.loads(pg.evaluate(HEAD_JS)):
            k = (x['cls'], x['t'][:18])
            if k not in heads: heads[k] = {**x, 'st': [st]}
            elif st not in heads[k]['st']: heads[k]['st'].append(st)
        for x in json.loads(pg.evaluate(COPY_JS)):
            k = (x['cls'], x['id'], x['t'][:30])
            if k not in copy: copy[k] = {**x, 'st': [st]}
            elif st not in copy[k]['st']: copy[k]['st'].append(st)
        for x in json.loads(pg.evaluate(CLICKY_JS)):
            k = (x['tag'], x['cls'], x['id'], x['t'][:12])
            if k not in clicky: clicky[k] = {**x, 'st': [st]}
            elif st not in clicky[k]['st']: clicky[k]['st'].append(st)
    out['heads390'] = sorted(heads.values(), key=lambda x: -x['h'])[:60]
    out['copy390'] = sorted(copy.values(), key=lambda x: -x['len'])[:90]
    out['clicky390'] = list(clicky.values())[:80]
    ctx.close()

    # 2) 모달 초점 — 도감 카드 열기 → Esc / 닫기 버튼 → 초점 어디로?
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    trig = pg.evaluate("""()=>{ const c=document.querySelector('#panelObjects .obj-card'); if(!c) return null; c.setAttribute('data-probe','1'); const nm=(c.innerText||'').replace(/\\s+/g,' ').trim().slice(0,30); c.focus&&c.focus(); c.click(); return {tag:c.tagName, cls:(c.className||'').toString().slice(0,30), tabindex:c.getAttribute('tabindex'), nm}; }""")
    pg.wait_for_timeout(900)
    open1 = pg.evaluate("""()=>{ const d=[...document.querySelectorAll('[role=dialog]')].filter(x=>{const r=x.getBoundingClientRect();return r.width>20&&r.height>20;})[0]; const a=document.activeElement; if(!d) return null; return {id:d.id, cls:(d.className||'').slice(0,30), modal:d.getAttribute('aria-modal'), labelled: d.getAttribute('aria-labelledby')||d.getAttribute('aria-label')||'', activeTag:a.tagName, activeCls:(a.className||'').toString().slice(0,30), inDlg:d.contains(a)}; }""")
    # Tab 몇 번 — 초점이 대화상자 밖으로 나가는지
    esc = []
    for i in range(25):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(15)
        a = pg.evaluate("()=>{ const d=[...document.querySelectorAll('[role=dialog]')].filter(x=>{const r=x.getBoundingClientRect();return r.width>20&&r.height>20;})[0]; const a=document.activeElement; return {inDlg: d? d.contains(a):null, tag:a.tagName, cls:(a.className||'').toString().slice(0,24), t:(a.innerText||a.getAttribute('aria-label')||'').replace(/\\s+/g,' ').trim().slice(0,16)}; }")
        esc.append(a)
    leaked = [a for a in esc if a['inDlg'] is False]
    pg.keyboard.press('Escape'); pg.wait_for_timeout(600)
    after_esc = pg.evaluate("()=>{ const d=[...document.querySelectorAll('[role=dialog]')].filter(x=>{const r=x.getBoundingClientRect();return r.width>20&&r.height>20;})[0]; const a=document.activeElement; return {open:d?1:0, tag:a.tagName, id:a.id||'', cls:(a.className||'').toString().slice(0,30), probe:a.getAttribute&&a.getAttribute('data-probe'), t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,22)}; }")
    out['modal'] = {'trigger': trig, 'open': open1, 'tab_leaked': len(leaked), 'leak_sample': leaked[:4], 'after_esc': after_esc}
    ctx.close()

    # 3) 1280 카드 hover — 테두리·그림자·변형 변화
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    hover = {}
    for st, sel in [('catalog', '#panelObjects .obj-card'), ('calendar', '.event-card, .dday-card, .cal-ev, .ev-card'),
                    ('sites', '.site-card'), ('news', '.nt-item, .news-item, .news-card'),
                    ('board', '.bd-post, .bd-item'), ('learn', '.learn-card, .lc-card')]:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st); pg.wait_for_timeout(900)
        info = pg.evaluate("""(sel)=>{ const e=document.querySelector(sel); if(!e) return null; const cs=getComputedStyle(e); const r=e.getBoundingClientRect();
          return {sel, found:true, cls:(e.className||'').toString().slice(0,30), tag:e.tagName, cursor:cs.cursor, trans:cs.transitionDuration, before:{border:cs.borderColor, shadow:cs.boxShadow.slice(0,40), tf:cs.transform, bg:cs.backgroundColor}, y:Math.round(r.top)}; }""", sel)
        if info:
            pg.evaluate("(sel)=>{ const e=document.querySelector(sel); if(e){ e.scrollIntoView({block:'center'}); } }", sel); pg.wait_for_timeout(250)
            try:
                pg.hover(sel, timeout=2000); pg.wait_for_timeout(350)
            except Exception as ex:
                info['hoverErr'] = str(ex)[:80]
            after = pg.evaluate("""(sel)=>{ const e=document.querySelector(sel); if(!e) return null; const cs=getComputedStyle(e);
              return {border:cs.borderColor, shadow:cs.boxShadow.slice(0,40), tf:cs.transform, bg:cs.backgroundColor}; }""", sel)
            info['after'] = after
        hover[st] = info
    out['hover1280'] = hover
    ctx.close()
    br.close()

pathlib.Path('/workspace/tools-out/probe_v3217.json').write_text(json.dumps(out, ensure_ascii=True, indent=1), encoding='utf-8')
import sys as _s
def _p(x): _s.stdout.write(x.encode('utf-8','replace').decode('utf-8')+'\n')
_p('=== modal ' + json.dumps(out['modal'], ensure_ascii=False)[:1200])
_p('=== hover')
for k, v in out['hover1280'].items():
    _p('  ' + k + ' ' + json.dumps(v, ensure_ascii=False)[:420])
_p('=== clicky ' + str(len(out['clicky390'])))
for x in out['clicky390'][:50]: _p('   ' + json.dumps(x, ensure_ascii=False)[:200])
_p('=== copy')
for x in out['copy390'][:60]: _p('  %3d %-24s %-14s %s [%s]' % (x['len'], x['cls'], x['id'], x['t'][:70], ','.join(x['st'][:2])))
_p('=== heads wrapping')
for x in out['heads390']:
    _p('  %s %-22s fs%.1f lh%d h%d lines%d | %s [%s]' % (x['tag'], x['cls'], x['fs'], x['lh'], x['h'], x['lines'], x['t'][:46], ','.join(x['st'][:2])))
