#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 실서버 — 손끝·포인터 작은 조작의 실제 누름 면 전수(20화면, 390·1280)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'before'
if MODE == 'before':
    BASE = 'https://parallax-kr.vercel.app'; srv = None
else:
    srv, BASE = T.local_server()

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

# elementFromPoint 로 위아래 ±26px 훑어 실제 닿는 높이를 잰다 — 라벨·::after·겹침 포함
HIT = r"""(minH) => {
  const out = []; const seen = new Set();
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  const els = vis.querySelectorAll('button, a[href], [role=button], summary, label, select, input:not([type=hidden]), textarea, [tabindex]');
  els.forEach(e => {
    if (e.closest('[hidden]') || e.closest('svg')) return;
    if (e.disabled) return;
    const r0 = e.getBoundingClientRect(); if (r0.width < 2 || r0.height < 2) return;
    const cs0 = getComputedStyle(e); if (cs0.display === 'none' || cs0.visibility === 'hidden') return;
    // 체크·라디오는 감싼 label 이 누름 면
    if (e.matches('input[type=checkbox], input[type=radio]') && e.closest('label')) return;
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const r = e.getBoundingClientRect();
    const cx = r.left + r.width / 2;
    const ok = x => !!x && (x === e || e.contains(x) || (e.htmlFor && x.id === e.htmlFor) || (x.closest && x.closest('label') === e));
    let cy = r.top + r.height / 2;
    if (!ok(document.elementFromPoint(cx, cy))) {
      let found = false;
      for (let fy = 0.25; fy <= 0.85 && !found; fy += 0.2) for (let fx = 0.15; fx <= 0.85 && !found; fx += 0.2) {
        if (ok(document.elementFromPoint(r.left + r.width * fx, r.top + r.height * fy))) { cy = r.top + r.height * fy; found = true; }
      }
      if (!found) return;
    }
    let top = cy, bot = cy;
    for (let y = cy - 0.5; y > cy - 30; y -= 0.5) { if (ok(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = cy + 0.5; y < cy + 30; y += 0.5) { if (ok(document.elementFromPoint(cx, y))) bot = y; else break; }
    const hitH = Math.round(bot - top);
    if (hitH >= minH) return;
    // 인라인 문장 속 링크(줄 높이가 글자 크기와 비슷한 a)는 제외 후보 표시용으로 남김
    const cls = (e.className || '').toString().slice(0, 34);
    const key = e.tagName + '|' + cls + '|' + (e.innerText || e.id || '').trim().slice(0, 16);
    if (seen.has(key)) return; seen.add(key);
    out.push({tag: e.tagName, type: e.getAttribute('type') || '', id: e.id || '', cls,
      w: Math.round(r.width), h: Math.round(r.height), hitH,
      t: (e.innerText || e.getAttribute('aria-label') || e.getAttribute('placeholder') || e.id || '').trim().replace(/\s+/g, ' ').slice(0, 30),
      inline: !!(e.parentElement && /^(P|LI|SPAN|DD|TD|LABEL)$/.test(e.parentElement.tagName) && e.tagName === 'A')});
  });
  return JSON.stringify(out);
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            rows = json.loads(pg.evaluate(HIT, 24))
            rows = [r for r in rows if not r['inline']]
            if rows:
                res['%d_%s' % (w, st)] = rows
                print('=== %d %s (%d)' % (w, st, len(rows)), flush=True)
                for r in rows[:10]: print('  ', json.dumps(r, ensure_ascii=False), flush=True)
        ctx.close()
    br.close()
if srv: srv.shutdown()
pathlib.Path('/workspace/tmp/v3204_probe').mkdir(parents=True, exist_ok=True)
pathlib.Path('/workspace/tmp/v3204_probe/hit_%s.json' % MODE).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE hit_%s.json' % MODE)
