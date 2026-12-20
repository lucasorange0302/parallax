#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.191 — 수정 전후 실측(실서버 또는 로컬).

  · 달력 일정 목록 제목+배지 「한국에서 안 보임」 중복
  · 달 위상 이름 앞의 「달」 중복(「달 밝은 달」·「달 보름달」·「달 가는 새벽달」·「달 하현 무렵」)
  · 「달 약 NN%」와 「달 NN%」 혼재
  · D-Day 카드의 「달 —」 잠재(자료에 moon '—' 인 일정 수)
  · 관측 명소 지도 「관측 좋음(60점 이상)」 기준이 보이는 글자에 있는지
  · 레드라이트에서 WCAG AA 미달인 작은 글자(.flag 낮 · .cat-tab-num)
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

CAL_JS = r"""() => {
  const items = [...document.querySelectorAll('#eventList .event-item')].map(it => {
    const strong = it.querySelector('.event-body strong');
    const badge = [...it.querySelectorAll('.event-meta .badge')].map(b => b.innerText.trim());
    const moon = [...it.querySelectorAll('.event-meta .small')].map(s => s.innerText.trim());
    return { title: strong ? strong.innerText.trim() : '', badge, moon };
  });
  const dup = items.filter(x => x.title.includes('한국에서 안 보임') && x.badge.includes('한국에서 안 보임'));
  const moons = [];
  document.querySelectorAll('#eventList .event-meta .small, #ddayRail .dd-meta, #ddayRailCal .dd-meta, #nextEvent span').forEach(e => moons.push(e.innerText.trim()));
  const moonRe = moons.filter(t => /달\s+\S/.test(t));
  const doubleMoon = moonRe.filter(t => /달\s+(밝은 달|보름달|가는 새벽달|하현 무렵|보름달)/.test(t));
  const descmoon = moonRe.filter(t => /달\s+[^\d]/.test(t));
  const yak = moons.filter(t => /달\s+약/.test(t));
  const dash = moons.filter(t => /달\s+—/.test(t));
  return JSON.stringify({ n: items.length, dup: dup.map(x => x.title), doubleMoon, descmoon, yak, dash,
    moons: moons.filter(s => s.includes('달')).slice(0, 40) });
}"""

SITES_JS = r"""() => {
  const foot = document.querySelector('.krmap-foot');
  const note = document.getElementById('krMapNote');
  const list = document.querySelector('.sites-cloud-note, #sitesCloudNote, .site-cloud-summary');
  const sec = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  const vis = sec ? sec.innerText : '';
  const has60 = /60점/.test(vis);
  return JSON.stringify({ foot: foot ? foot.innerText : '', note: note ? note.innerText : '',
    noteTitle: note ? note.title : '', has60,
    sixty: (vis.match(/.{0,25}60점.{0,25}/g) || []).slice(0, 6),
    good: (vis.match(/.{0,20}관측 좋.{0,20}/g) || []).slice(0, 6) });
}"""

CONTRAST_JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const bgOf = el => { let n = el, stack = []; while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) stack.push(c); if (c && c.a >= 0.99) break; n = n.parentElement; }
    stack.reverse(); let base = {r:6,g:8,b:14,a:1}; stack.forEach(c => { base = mix(c, base); }); return base; };
  const out = [];
  document.querySelectorAll('.flag, .cat-tab-num').forEach(e => {
    const r = e.getBoundingClientRect(); if (!r.width || !r.height) return;
    const cs = getComputedStyle(e); const col = parse(cs.color); if (!col) return;
    const bg = bgOf(e); const fg = col.a < 1 ? mix(col, bg) : col;
    out.push({ cls: e.className.toString().slice(0,30), t: e.innerText.trim().slice(0,12),
      cr: +ratio(fg, bg).toFixed(2), fs: +parseFloat(cs.fontSize).toFixed(1), color: cs.color });
  });
  return JSON.stringify(out);
}"""


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, local = T.local_server()
        b = BASE or local
        # 달력 (390)
        ctx, pg, errs = T.open_page(br, b, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        d = json.loads(pg.evaluate(CAL_JS))
        print('== 달력 390 ==')
        print(json.dumps({k: v for k, v in d.items() if k != 'moons'}, ensure_ascii=False, indent=1))
        print('  moons:', d['moons'][:30])
        ctx.close()
        # 명소 (390)
        ctx, pg, errs = T.open_page(br, b, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200)
        print('== 명소 390 ==')
        print(json.dumps(json.loads(pg.evaluate(SITES_JS)), ensure_ascii=False, indent=1))
        ctx.close()
        # 레드라이트 대비 (390 today + catalog, 1280 catalog)
        for path, vp, mob, hash_ in [('mobile.html', (390, 844), True, '#today'), ('mobile.html', (390, 844), True, '#catalog'),
                                     ('desktop.html', (1280, 800), False, '#catalog')]:
            ctx, pg, errs = T.open_page(br, b, path, hash_, viewport=vp, mobile=mob,
                                        init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1600)
            r = json.loads(pg.evaluate(CONTRAST_JS))
            low = [x for x in r if x['cr'] < 4.5]
            print('== red %s %s — AA 미달 %d/%d ==' % (hash_, vp[0], len(low), len(r)))
            seen = {}
            for x in low:
                seen.setdefault((x['cls'], x['cr'], x['fs'], x['color']), x['t'])
            for k, t in seen.items():
                print('   ', k, '예:', t)
            ctx.close()
        br.close()
        srv.shutdown()


main()
