#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 before/after 측정 — 겹침 창 링크 누름 높이 · D-Day night/at 카드 · 화면 랜드마크 이름."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/workspace/tmp/v3205/measure_before.json')

# elementFromPoint 로 실제 누름 높이 측정
HIT = r"""(sel) => {
  return JSON.stringify([...document.querySelectorAll(sel)].filter(e => e.getClientRects().length).map(e => {
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const r = e.getBoundingClientRect(); const cx = r.left + r.width / 2;
    const okp = x => !!x && (x === e || e.contains(x));
    let top = r.top + r.height / 2, bot = top;
    for (let y = r.top + r.height / 2 - 0.5; y > r.top - 20; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = r.top + r.height / 2 + 0.5; y < r.bottom + 20; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
    return {w: Math.round(r.width), h: Math.round(r.height), hitH: Math.round(bot - top), t: (e.innerText || '').trim().slice(0, 22)};
  }));
}"""

rep = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) 라이선스 창 · 상세 창 링크 누름 높이
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#manual', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }")
        pg.wait_for_timeout(1000)
        lic = json.loads(pg.evaluate(HIT, '#licOverlay a.lic-n, #licOverlay a.lic-tag-l'))
        ctx.close()
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#catalog', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        pg.evaluate("() => { const e = document.querySelector('#catalog .obj-card'); if (e) e.click(); }")
        pg.wait_for_timeout(1400)
        sg = json.loads(pg.evaluate(HIT, '#modal a.sg-link, #modal a.cp-link'))
        ctx.close()
        key = '%dx%d' % (w, h)
        rep[key] = {
            'license': {'n': len(lic), 'under24': len([x for x in lic if x['hitH'] < 24]),
                        'heights': sorted(set((x['h'], x['hitH']) for x in lic)),
                        'sample': lic[0] if lic else None},
            'detail_link': {'n': len(sg), 'under24': len([x for x in sg if x['hitH'] < 24]),
                            'list': [(x['w'], x['h'], x['hitH'], x['t']) for x in sg[:3]]},
        }
        print(key, json.dumps(rep[key], ensure_ascii=False)[:500], flush=True)

    # 2) D-Day night/at 카드 · 점수 · 점프 · 랜드마크
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        info = json.loads(pg.evaluate(r"""() => {
          const lst = DDay.list();
          const cards = [...document.querySelectorAll('#ddayRail .dd-card')].map(c => ({
            t: (c.querySelector('.dd-title')||{}).innerText || '', go: (c.querySelector('.dd-go')||{}).innerText || '',
            rating: (c.querySelector('.dd-rating')||{}).innerText || '', aria: c.getAttribute('aria-label') || ''}));
          const ev = (window.SKY_DATA.events || []).filter(e => e.night || ['사분의자리','수성 서방'].some(k => (e.title||'').includes(k)))
            .map(e => ({date: e.date, night: e.night || null, at: e.at || null, title: e.title.slice(0, 24)}));
          const scores = {};
          ['2027-01-03','2027-01-04','2027-03-16','2027-03-17','2027-12-14','2027-12-15','2027-12-22','2027-12-23'].forEach(d => { scores[d] = OneulBam.nightScore(d).score; });
          return JSON.stringify({list: lst.map(x => ({date: x.date, time: x.time, title: x.title.slice(0,22)})), cards, ev, scores});
        }"""))
        # 랜드마크
        lm = json.loads(pg.evaluate(r"""() => {
          const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
          return JSON.stringify(vis.map(s => ({view: s.getAttribute('data-view'), name: s.getAttribute('aria-label') || s.getAttribute('aria-labelledby') || ''})));
        }"""))
        rep['dday_%dx%d' % (w, h)] = {'cards': info['cards'], 'list': info['list'], 'ev': info['ev'], 'scores': info['scores'], 'landmark_today': lm}
        print('dday %dx%d' % (w, h), json.dumps(info['cards'][3:6], ensure_ascii=False)[:400], flush=True)
        ctx.close()

    # 랜드마크 20 화면 전수(390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
    lm = {}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st)
        pg.wait_for_timeout(380 if st not in ('live','skymap','sites','spacearchive','news') else 750)
        lm[st] = pg.evaluate(r"""() => { const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
          return vis ? (vis.getAttribute('aria-label') || (vis.getAttribute('aria-labelledby') ? (document.getElementById(vis.getAttribute('aria-labelledby'))||{}).innerText||'labelledby' : '')) : 'NONE'; }""")
    rep['landmarks'] = lm
    rep['landmark_named'] = sum(1 for v in lm.values() if v)
    print('landmarks named %d/20' % rep['landmark_named'], json.dumps(lm, ensure_ascii=False), flush=True)
    ctx.close()

    # 3) 사분의자리 D-Day 카드 점프 결과 (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    idx = pg.evaluate("() => DDay.list().findIndex(x => x.title.includes('사분의자리'))")
    pg.evaluate("(i) => { const c = document.querySelector('#ddayRail [data-dd=\"' + i + '\"]'); if (c) c.click(); }", idx)
    pg.wait_for_timeout(1100)
    rep['quad_jump'] = json.loads(pg.evaluate(r"""() => JSON.stringify({idx: %d, date: OneulBam.state.dateStr, time: OneulBam.state.timeStr, view: (window.__views && __views.current && __views.current()) || location.hash,
      liveClock: (window.LiveSky && LiveSky.play && LiveSky.play().clock) || ''})""" % idx))
    print('quad jump', rep['quad_jump'], flush=True)
    ctx.close()
    br.close()

OUT.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE', OUT)
