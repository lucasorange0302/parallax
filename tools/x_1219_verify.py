#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.196 실측 — 인용 부호 · 운영시간 ~시 · 달 표기 · 카드 제목 줄 · 30일 안내."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)

WX_FIX = """try {
  const d = new Date(Date.now() + 9 * 3600000);
  const today = d.toISOString().slice(0, 10);
  const p = today.split('-').map(Number);
  const next = new Date(Date.UTC(p[0], p[1] - 1, p[2] + 1)).toISOString().slice(0, 10);
  const clouds = [39, 39, 17, 23, 37, 26, 37, 38, 66, 65, 59, 45, 47];
  const series = [];
  for (let a = 18; a <= 23; a++) series.push({ abs: a, hour: a, day: today, clock: a, cloud: clouds[a - 18], prob: 0, mm: 0 });
  for (let b = 0; b <= 6; b++) series.push({ abs: 24 + b, hour: b, day: next, clock: b, cloud: clouds[6 + b], prob: 0, mm: 0 });
  const snap = { status: 'ok', date: today, lat: 37.5665, lon: 126.978, series: series,
                 fetchedAt: Date.now() - 60000, tz: 'Asia/Seoul' };
  localStorage.setItem('skywx.37.57|126.98|' + today, JSON.stringify({ ts: Date.now(), snap: snap }));
} catch (e) {}"""

DQ = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({dq: [], tq: []});
  const out = {dq: [], tq: []};
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || ''); if (!t.trim()) continue;
    const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    for (const m of t.matchAll(/"[^"\n]{1,60}"/g)) out.dq.push(m[0].slice(0, 40));
    for (const m of t.matchAll(/\d{1,2}:\d{2}\s*~\s*\d{1,2}(?::\d{2})?(?:시)?|\d{1,2}~\d{1,2}시/g)) out.tq.push(m[0]);
  }
  return JSON.stringify(out);
}"""

ORPHAN_TITLE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('.dd-title, .event-body strong').forEach(el => {
    if (el.closest('[hidden]')) return;
    const range = document.createRange(); range.selectNodeContents(el);
    const txt = el.innerText.trim(); const ls = [];
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) {
      for (let i = 0; i < n.nodeValue.length; i++) {
        range.setStart(n, i); range.setEnd(n, i + 1);
        const b = range.getBoundingClientRect();
        let L = ls.find(x => Math.abs(x.y - b.top) <= 2);
        if (!L) { L = {y: b.top, t: ''}; ls.push(L); }
        L.t += n.nodeValue[i];
      }
    }
    const lines = ls.map(x => x.t.trim()).filter(Boolean);
    if (lines.length >= 2) {
      const last = lines[lines.length - 1];
      if (last.replace(/[\s.,)」]/g, '').length <= 3) out.push({cls: el.className, last, text: txt.slice(0, 50)});
    }
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if REMOTE else T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=WX_FIX)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    all_dq = []; all_tq = []; states_dq = {}
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(650)
        d = json.loads(pg.evaluate(DQ))
        if st not in ('notices', 'spacearchive'):
            all_dq += d['dq']
            if d['dq']: states_dq[st] = d['dq'][:6]
        all_tq += [{'st': st, 'x': x} for x in d['tq']]
    print('DQ (notices/spacearchive excluded):', len(all_dq), json.dumps(states_dq, ensure_ascii=False)[:600])
    print('TQ (~ time ranges visible):', len(all_tq), json.dumps(all_tq, ensure_ascii=False)[:400])
    # orphan titles
    pg.evaluate("location.hash = '#today'"); pg.wait_for_timeout(700)
    o1 = json.loads(pg.evaluate(ORPHAN_TITLE))
    pg.evaluate("location.hash = '#calendar'"); pg.wait_for_timeout(900)
    o2 = json.loads(pg.evaluate(ORPHAN_TITLE))
    print('ORPHAN today:', json.dumps(o1, ensure_ascii=False)[:400])
    print('ORPHAN calendar:', len(o2), json.dumps([x['text'] for x in o2], ensure_ascii=False)[:400])
    # today label & moon facts & sites hours text
    pg.evaluate("location.hash = '#today'"); pg.wait_for_timeout(800)
    d = json.loads(pg.evaluate(r"""() => {
      const row = document.querySelector('#heroSummary .sum-side-row .term');
      const rows = [...document.querySelectorAll('#heroSummary .sum-side-row')].map(r => r.innerText.replace(/\s+/g,' ').trim()).slice(0,6);
      const l = document.querySelector('#heroSummary .sum-side-row .term');
      const rr = l ? l.getBoundingClientRect() : null;
      const mo = document.querySelector('#heroMoonRS'); const mr = mo ? mo.getBoundingClientRect() : null;
      const sn = document.querySelector('#sites') ;
      return JSON.stringify({rows, labelTip: l ? l.getAttribute('data-tip') : '', labelW: rr ? Math.round(rr.width) : 0,
        moonRight: mr ? Math.round(mr.right) : 0, vw: innerWidth,
        note: (document.querySelector('.panel[data-dash=best] .panel-note') || {}).innerText || '',
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
    }"""))
    print('TODAY:', json.dumps(d, ensure_ascii=False)[:700])
    pg.evaluate("location.hash = '#sites'"); pg.wait_for_timeout(900)
    d2 = pg.evaluate("() => { const c=document.getElementById('siteList'); return c ? c.innerText : document.querySelector('#sites').innerText.slice(0,1500); }")
    import re
    m = re.search(r'[^\n]*18:30[^\n]*', d2)
    print('SITES hours line:', (m.group(0) if m else '')[:200])
    print('SITES ~시 count:', len(re.findall(r'\d{1,2}~\d{1,2}시', d2)), '18:30–21:00 present:', '18:30–21:00' in d2)
    print('ERRS:', errs[:3])
    ctx.close()
    if srv: srv.shutdown()
    br.close()
