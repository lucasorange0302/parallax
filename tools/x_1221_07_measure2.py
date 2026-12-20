#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.218 측정 — 필터 칩 묶음 이름표 · 머리말 스크롤 그림자 · 레일 높이 · 문구 8차. (로컬/실서버 공용)"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else ('local' if ARG == 'local' else 'before')
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

GROUPS = r"""() => {
  const out = [];
  document.querySelectorAll('.chip-row').forEach(el => {
    out.push({id: el.id || '', cls: (el.className || '').toString().slice(0, 40),
      role: el.getAttribute('role') || '', label: el.getAttribute('aria-label') || '', lb: el.getAttribute('aria-labelledby') || '',
      visible: !el.closest('[hidden]') && el.getBoundingClientRect().width > 2});
  });
  return JSON.stringify(out);
}"""

out = {'base': BASE, 'chipRows': {}, 'header': {}, 'rail': {}, 'renderLens': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # ---- 필터 칩 묶음 (390, 20개 화면 누적)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    agg = {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(760 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1180)
        for g in json.loads(pg.evaluate(GROUPS)):
            k = g['id'] or g['cls']
            if k not in agg:
                agg[k] = {**g, 'st': [st]}
            elif st not in agg[k]['st']:
                agg[k]['st'].append(st)
            agg[k]['visible'] = agg[k]['visible'] or g['visible']
    rows = list(agg.values())
    labeled = [r for r in rows if (r['role'] in ('group', 'tablist') and (r['label'] or r['lb']))]
    out['chipRows'] = {'total': len(rows), 'labeled': len(labeled),
                       'unlabeled': [{'id': r['id'], 'cls': r['cls'], 'st': r['st'][:2]} for r in rows if r not in labeled],
                       'rows': [{'id': r['id'] or r['cls'], 'role': r['role'], 'label': r['label'] or r['lb'], 'vis': r['visible']} for r in rows]}
    print('CHIPROWS total %d labeled %d' % (len(rows), len(labeled)))
    for r in out['chipRows']['unlabeled']: print('   NO LABEL', json.dumps(r, ensure_ascii=False))
    for r in out['chipRows']['rows']: print('   ', json.dumps(r, ensure_ascii=False)[:170])
    ctx.close()

    # ---- 머리말 스크롤 그림자 · 레일 높이 (1280)
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    H0 = """() => { const h=document.querySelector('.site-header'); const cs=getComputedStyle(h); return {cls:h.className, shadow:cs.boxShadow.slice(0,60), border:cs.borderBottomColor, td:cs.transitionDuration.split(',')[0].trim()}; }"""
    out['header']['top'] = pg.evaluate(H0)
    pg.evaluate("window.scrollTo(0, 420)"); pg.wait_for_timeout(500)
    out['header']['scrolled'] = pg.evaluate(H0)
    H1 = """() => { const s=document.querySelector('.app-side'); const cs=getComputedStyle(s); const r=s.getBoundingClientRect(); return {top:cs.top, height:cs.height, bottom:Math.round(r.bottom), vh:innerHeight}; }"""
    out['rail'] = pg.evaluate(H1)
    pg.evaluate("window.scrollTo(0, 0)"); pg.wait_for_timeout(500)
    out['header']['back'] = pg.evaluate(H0)
    print('HEADER top', json.dumps(out['header']['top'], ensure_ascii=False))
    print('HEADER scrolled', json.dumps(out['header']['scrolled'], ensure_ascii=False))
    print('HEADER back', json.dumps(out['header']['back'], ensure_ascii=False))
    print('RAIL', json.dumps(out['rail'], ensure_ascii=False))
    ctx.close()

    # ---- red-light 1280 스크롤 그림자
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("window.scrollTo(0, 420)"); pg.wait_for_timeout(500)
    out['header']['scrolled_red'] = pg.evaluate(H0)
    out['header']['scrolled_red']['red'] = pg.evaluate("()=>document.body.classList.contains('red')")
    print('HEADER scrolled red', json.dumps(out['header']['scrolled_red'], ensure_ascii=False))
    ctx.close()

    # ---- 390 실제 화면 문구 길이(평문)
    COPYJS = r"""() => { const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
      const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
      pick('skc-hint','p.skc-hint','칸 색·숫자는'); pick('con-foot','#conFoot','연결선은'); pick('events-foot','p.panel-foot','카드를 누르면');
      pick('planet-foot','p.panel-foot','출·남중·몰'); pick('catalog-sub','.section-sub','검색창 하나로'); pick('archive-sub','.section-sub','제임스 웹');
      pick('find-tip1','.mn-find-tip','화면 갈아'); pick('find-tip2','.mn-find-tip','기능 찾기');
      pick('lunar1','.lunar-note p','2027년 월식'); pick('lunar2','.lunar-note p','다음 기회');
      return JSON.stringify(out); }"""
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    got = {}
    for st in ('today', 'catalog', 'calendar', 'spacearchive', 'manual'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(850 if st not in ('spacearchive',) else 1400)
        for k, v in json.loads(pg.evaluate(COPYJS)).items():
            if k not in got: got[k] = v
    out['renderLens'] = {k: len(v) for k, v in got.items()}
    print('RENDER LENS', json.dumps(out['renderLens'], ensure_ascii=False))
    for k, v in got.items(): print('   ', k, len(v), v[:150])
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
pathlib.Path('/workspace/tools-out/v3218/measure2_%s.json' % TAG).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print('SAVED', TAG)
