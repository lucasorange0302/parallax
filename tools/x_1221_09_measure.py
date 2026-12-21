#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.219 측정 — ARIA 연결·이름표 · 문구 9차 · 스크롤바 · 최종 확인일. (로컬/실서버 공용)"""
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
OUT = pathlib.Path('/workspace/screenshots/v3219'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

GROUPS_JS = r"""() => {
  const out = [];
  document.querySelectorAll('[role=tablist], [role=group], [role=radiogroup], [role=menu], [role=listbox]').forEach(el => {
    if (!(el.getAttribute('aria-label') || el.getAttribute('aria-labelledby'))) out.push({role: el.getAttribute('role'), id: el.id, cls: (el.className || '').toString().slice(0, 36)});
  });
  return JSON.stringify(out);
}"""

out = {'base': BASE, 'unnamed': {}, 'aria': {}, 'scroll': {}, 'copy': {}, 'learn': '', 'dates': ''}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    # 1) 이름 없는 tablist/group (20화면 누적)
    un = {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1050)
        for u in json.loads(pg.evaluate(GROUPS_JS)):
            un[json.dumps(u, ensure_ascii=False)] = st
    out['unnamed'] = {'count': len(un), 'items': list(un.keys())[:5], 'states': sorted(set(un.values()))}

    # 2) aria 연결들
    out['aria']['btnCustom'] = pg.evaluate("()=>{const b=document.getElementById('btnCustom'); return b? [b.getAttribute('aria-controls'), b.getAttribute('aria-expanded')] : null}")
    out['aria']['conCount'] = pg.evaluate("()=>{const e=document.getElementById('conCount'); return e? [e.getAttribute('aria-live'), (e.innerText||'').trim()] : null}")
    pg.evaluate("()=>{ location.hash='#lab'; }"); pg.wait_for_timeout(800)
    out['aria']['labTabs'] = pg.evaluate("()=>{const e=document.getElementById('labTabs'); return e? [e.getAttribute('role'), e.getAttribute('aria-label')] : null}")
    pg.evaluate("()=>{ location.hash='#learn'; }"); pg.wait_for_timeout(1400)
    pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }"); pg.wait_for_timeout(1200)
    out['aria']['learn'] = pg.evaluate("""()=>{ const hs=[...document.querySelectorAll('.learn-unit-head')]; return hs.map(h=>{ const b=document.getElementById(h.getAttribute('aria-controls')); return [h.id||'', h.getAttribute('aria-controls')||'', b? (b.getAttribute('role')||''):'', b? (b.getAttribute('aria-labelledby')||''):'']; }); }""")
    pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const b=document.getElementById('tabConst'); if(b) b.click(); }"); pg.wait_for_timeout(800)
    out['aria']['west'] = pg.evaluate("""()=>{ const c=[...document.querySelectorAll('.con-card:not(.east-card)')]; return [c.length, c.filter(x=>x.getAttribute('aria-haspopup')==='dialog').length, c.filter(x=>x.hasAttribute('aria-expanded')).length]; }""")
    pg.evaluate("()=>{ const b=document.getElementById('conCultureBtn'); if(b) b.click(); }"); pg.wait_for_timeout(800)
    out['aria']['east'] = pg.evaluate("""()=>{ const c=[...document.querySelectorAll('.con-card.east-card')]; return [c.length, c.filter(x=>x.getAttribute('aria-haspopup')==='dialog').length, c.filter(x=>x.hasAttribute('aria-expanded')).length]; }""")
    pg.evaluate("()=>{ if (window.SpaceUI && SpaceUI.openAI) SpaceUI.openAI(); }"); pg.wait_for_timeout(600)
    out['aria']['aiGear'] = pg.evaluate("()=>{const g=document.getElementById('aiGear'); return g? [g.getAttribute('aria-controls'), g.getAttribute('aria-expanded')] : null}")

    # 3) 스크롤바 (390 normal + red)
    SC = "() => { const cs = getComputedStyle(document.documentElement); return [cs.scrollbarWidth, cs.scrollbarColor]; }"
    out['scroll']['390_normal'] = pg.evaluate(SC)
    pg.evaluate("()=>{ document.body.classList.add('red'); }"); pg.wait_for_timeout(200)
    out['scroll']['390_red'] = pg.evaluate(SC)
    ctx.close()

    # 4) 1280 스크롤바 · 문구 · 확인일
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    SC = "() => { const cs = getComputedStyle(document.documentElement); return [cs.scrollbarWidth, cs.scrollbarColor]; }"
    out['scroll']['1280_normal'] = pg.evaluate(SC)
    pg.evaluate("()=>{ document.body.classList.add('red'); }"); pg.wait_for_timeout(200)
    out['scroll']['1280_red'] = pg.evaluate(SC)
    pg.evaluate("()=>{ document.body.classList.remove('red'); }")
    out['dates'] = pg.evaluate("""()=>{ const m=document.querySelector('.mn-lic-note'); const f=document.querySelector('.fresh-note'); const w=document.querySelector('.site-warn-note'); return {lic: m? (m.innerText||'').trim().slice(0, 30):'', fresh: f? (f.innerText||'').replace(/\\s+/g,' ').trim().slice(0, 40):'', warn: w? (w.innerText||'').replace(/\\s+/g,' ').trim().slice(0, 32):''}; }""")
    ctx.close()

    # 5) 문구 11줄 실제 문자 수 (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    JSP = r"""() => { const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
      const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
      pick('guide-foot','p.panel-foot','해 진 뒤'); pick('fresh-note','.fresh-note','일정 최종 확인일');
      pick('nt-foot','.nt-foot','이 기록은'); pick('glossary-sub','.section-sub','천문학 용어');
      pick('calc-help','.calc-help','망원경+아이피스'); pick('manual-sub','.section-sub','세 단계로');
      pick('lf-photo-note','.lf-photo-note','붙인 사진은'); pick('skymap-hint','.skymap-hint','두 손가락');
      pick('liveHelp','#liveHelp','버튼으로 돌려'); pick('liveMagDeclNote','#liveMagDeclNote','이 지역 자북');
      const fe=document.querySelector('.footer-note'); if(fe) out['footer-note']=(fe.innerText||'').replace(/\s+/g,' ').trim();
      return JSON.stringify(out); }"""
    got = {}
    for st in ('today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'notices', 'learn', 'guide', 'glossary', 'lab', 'manual'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'news') else 1150)
        for k, v in json.loads(pg.evaluate(JSP)).items():
            if k not in got and v: got[k] = v
    out['copy'] = {k: [len(v), v[:26]] for k, v in sorted(got.items())}
    out['copy_total'] = sum(l for l, _ in out['copy'].values())
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('measure_%s.json' % TAG)).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print('===', TAG, BASE)
print('unnamed', out['unnamed']['count'], out['unnamed']['items'])
print('aria', json.dumps({k: v for k, v in out['aria'].items() if k != 'learn'}, ensure_ascii=False))
print('learn', [(x[0], x[1], x[2], x[3]) for x in out['aria']['learn']])
print('scroll', out['scroll'])
print('dates', json.dumps(out['dates'], ensure_ascii=False))
print('copy', out['copy_total'], json.dumps(out['copy'], ensure_ascii=False))
