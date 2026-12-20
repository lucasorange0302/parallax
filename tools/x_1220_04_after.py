#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.206 로컬 — ① 지도 마커 누른 자리 가장 가까운 곳 · ② 화면 제목 줄 나눔 · ③ 기록관 숫자–단위 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/tmp/v3206')
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']

HEAD_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('.section-head h1, .section-head h2').forEach(h => {
    if (h.closest('[hidden]')) return;
    const r = h.getBoundingClientRect(); if (r.width < 5) return;
    const cs = getComputedStyle(h);
    const range = document.createRange(); range.selectNodeContents(h);
    const rects = [...range.getClientRects()].filter(x => x.width > 2 && x.height > 2);
    const lines = [];
    for (const x of rects) {
      const L = lines.find(l => Math.abs(l.top - Math.round(x.top)) <= 6);
      if (L) { L.left = Math.min(L.left, x.left); L.right = Math.max(L.right, x.right); L.top = Math.min(L.top, x.top); }
      else lines.push({top: Math.round(x.top), left: x.left, right: x.right});
    }
    lines.forEach(l => l.w = l.right - l.left);
    const last = lines[lines.length - 1].w, maxw = Math.max(...lines.map(l => l.w));
    out.push({t: (h.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 34), n: lines.length,
      lastRatio: Math.round(last / maxw * 100), lw: Math.round(last), maxw: Math.round(maxw),
      h: Math.round(r.height), tw: cs.textWrap || cs.textWrapStyle});
  });
  return JSON.stringify(out);
}"""

MEASURE_MAP = r"""(layer) => {
  const svg = document.querySelector('#krMap');
  const r = svg.getBoundingClientRect();
  const els = [...svg.querySelectorAll('.kr-pt')].filter(g => g.getClientRects().length);
  const out = [];
  for (const g of els) {
    const c = g.querySelector('.kr-dot').getBoundingClientRect();
    const cx = c.left + c.width / 2, cy = c.top + c.height / 2;
    if (cx < 2 || cy < 2 || cx > innerWidth - 2 || cy > innerHeight - 2) { out.push({id: g.getAttribute('data-kr'), off: true}); continue; }
    // 손끝 반경 20px 안에서 '가장 가까운 마커' 규칙으로 이 마커가 골라지는 넓이 (점·이름표 직접 누름 제외)
    const pts = els.map(q => { const d = q.querySelector('.kr-dot').getBoundingClientRect(); return {k: q.getAttribute('data-kr'), x: d.left + d.width / 2, y: d.top + d.height / 2}; });
    let n = 0;
    for (let dx = -20; dx <= 20; dx += 1) for (let dy = -20; dy <= 20; dy += 1) {
      if (dx * dx + dy * dy > 400) continue;
      const x = cx + dx, y = cy + dy; if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) continue;
      let best = null, bd = 21;
      for (const p of pts) { const d = Math.hypot(p.x - x, p.y - y); if (d < bd) { bd = d; best = p.k; } }
      if (best === g.getAttribute('data-kr')) n += 1;
    }
    out.push({id: g.getAttribute('data-kr'), name: g.getAttribute('aria-label'), dia: Math.round(2 * Math.sqrt(n / Math.PI) * 10) / 10});
  }
  return JSON.stringify({svgW: Math.round(r.width), marks: out});
}"""

res = {'head': {}, 'map': {}, 'records': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    # 1) heading balance 360 / 390
    for w in (360, 390):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(w, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        rows = []
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(450)
            for x in json.loads(pg.evaluate(HEAD_JS)):
                if x['n'] > 1:
                    rows.append({'st': st, **x})
        bad = [x for x in rows if x['lastRatio'] < 40]
        res['head'][w] = rows
        print('HEAD %d — 2줄 제목 %d개 · 마지막 줄 40%% 아래 %d개' % (w, len(rows), len(bad)), flush=True)
        for x in rows: print('   %-11s %2d%% %s.%s :: %s' % (x['st'], x['lastRatio'], x['lw'], x['maxw'], x['t']), flush=True)
        ctx.close()

    # 2) map — 실제 마우스로 점 가운데 누르기 (17/34/51) + 넓이
    for w, h, mob in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#sites', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1700)
        pg.evaluate("() => { const m = document.querySelector('#krMap'); if (m) m.scrollIntoView({block: 'center', behavior: 'instant'}); }")
        pg.wait_for_timeout(300)
        for layer in ['region', 'site', 'both']:
            pg.evaluate("(l) => { const b = document.querySelector('[data-kr-layer=\"' + l + '\"]'); if (b) b.click(); }", layer)
            pg.wait_for_timeout(400)
            m = json.loads(pg.evaluate(MEASURE_MAP, layer))
            ms = [x for x in m['marks'] if not x.get('off')]
            # 실제 클릭: 점 가운데
            pg.evaluate("() => KrMap.select(null)")
            wrong = []
            for x in ms:
                pg.evaluate("(k) => { const g = document.querySelector('#krMap [data-kr=\"' + k + '\"]'); g.scrollIntoView({block: 'center', behavior: 'instant'}); }", x['id'])
                c = pg.evaluate("(k) => { const d = document.querySelector('#krMap [data-kr=\"' + k + '\"] .kr-dot').getBoundingClientRect(); return {x: d.left + d.width / 2, y: d.top + d.height / 2}; }", x['id'])
                pg.mouse.click(c['x'], c['y']); pg.wait_for_timeout(90)
                sel = pg.evaluate("() => KrMap.state().sel")
                if sel != x['id']: wrong.append({'want': x['id'], 'got': sel, 'name': x['name']})
            under = [x for x in ms if x['dia'] < 24]
            res['map']['%d_%s' % (w, layer)] = {'n': len(ms), 'under24': len(under), 'min': min([x['dia'] for x in ms] or [0]), 'wrong': wrong,
                                               'smallest': sorted([(x['dia'], x['name']) for x in ms])[:5]}
            print('MAP %4d %-6s n %2d | dia<24 %2d | min %.1f | 가운데 눌러 다른 것 골라짐 %d %s' % (
                w, layer, len(ms), len(under), min([x['dia'] for x in ms] or [0]), len(wrong), wrong[:3]), flush=True)
            print('      smallest:', [(d, n.split(' — ')[0]) for d, n in sorted([(x['dia'], x['name']) for x in ms])[:5]], flush=True)
        ctx.close()

    # 3) records text
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    txt = pg.evaluate("() => document.getElementById('recList').innerText")
    res['records'] = {'bad2019': '2019 년' in txt, 'bad274': '274 개' in txt, 'ok2019': '2019년' in txt, 'ok274': '274개' in txt,
                      'm87': pg.evaluate("() => document.querySelector('[data-rec=\"m87star\"] .rec-value').innerText"),
                      'sat': pg.evaluate("() => document.querySelector('[data-rec=\"saturnmoons\"] .rec-value').innerText")}
    print('RECORDS', json.dumps(res['records'], ensure_ascii=False), flush=True)
    ctx.close()
    br.close(); srv.shutdown()
(OUT / 'after_probe.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')
