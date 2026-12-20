#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.214 before/after 실측 — 「맨 위로」 버튼 · 표 머리글 scope · 안내 문구 9줄 · 탭 순서."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3214'); OUT.mkdir(parents=True, exist_ok=True)
J = lambda x: json.loads(x) if isinstance(x, str) else x

TOP_STATE = r"""()=>{const b=document.getElementById('toTop'); if(!b) return null; const cs=getComputedStyle(b); const r=b.getBoundingClientRect(); const tb=document.getElementById('tabBar'); const tr=tb?tb.getBoundingClientRect():null;
  const a=document.activeElement;
  return JSON.stringify({shown:b.classList.contains('is-shown'), vis:cs.visibility, op:cs.opacity, w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left), right:Math.round(r.right), bottom:Math.round(r.bottom), top:Math.round(r.top),
    bg:cs.backgroundColor, bc:cs.borderColor, color:cs.color, tab:b.getAttribute('tabindex'), aria:b.getAttribute('aria-hidden'),
    tabTop: tr && tr.height? Math.round(tr.top) : null, y:Math.round(scrollY), active:a.tagName+'#'+a.id+'|'+((a.innerText||'').replace(/\s+/g,' ').trim().slice(0,20)), trans:cs.transitionDuration});}"""

COPY = r"""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
  const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
  pick('ltc-note','p.ltc-note','0~11시는'); pick('liveCompNote','#liveCompNote','실내에서는'); pick('liveDayHint','#liveDayHint','지금은 낮입니다');
  pick('conLead','#conLead','한국 하늘'); pick('skc-hint','p.skc-hint','칸 색·숫자는'); pick('site-warn-note','.site-warn-note','정보 최종 확인일');
  pick('calc-help','p.calc-help','아이피스'); pick('footer-note','.footer-note','패럴랙스지도.html'); pick('ncHint','#ncHint','「이미지로 저장」');
  return JSON.stringify(out); }"""

rep = {'base': BASE, 'tag': TAG}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # A. toTop 390 + 1280
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html'), (360, 800, True, 'mobile.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#manual', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        d = {'has': pg.evaluate("()=>!!document.getElementById('toTop')")}
        d['top'] = J(pg.evaluate(TOP_STATE))
        # first tab stop from body
        pg.evaluate("()=>{ document.activeElement && document.activeElement.blur && document.activeElement.blur(); window.scrollTo(0,0); }")
        pg.keyboard.press('Tab'); pg.wait_for_timeout(80)
        d['firstTab'] = pg.evaluate("()=>{const a=document.activeElement; return a.tagName+'.'+(a.className||'').toString().slice(0,16)+' :: '+(a.innerText||'').trim().slice(0,14);}")
        pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(420)
        d['y900'] = J(pg.evaluate(TOP_STATE))
        d['focus'] = None
        if d['has']:
            pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(120)
            d['focus'] = J(pg.evaluate("""()=>{const b=document.getElementById('toTop'); const cs=getComputedStyle(b); return JSON.stringify({fv:b.matches(':focus-visible'), out:cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor});}"""))
            pg.screenshot(path=str(OUT / ('%s_totop_%d.png' % (TAG, w))))
            pg.keyboard.press('Enter'); pg.wait_for_timeout(1500)
            d['afterClick'] = J(pg.evaluate(TOP_STATE))
        d['errs'] = errs[:2]
        rep['top_%d' % w] = d
        print('TOP', w, json.dumps(d, ensure_ascii=False)[:700], flush=True)
        ctx.close()
    # B. red + reduced motion (390)
    for nm, extra in [('red', "try{localStorage.setItem('ob.red','1');}catch(e){}"), ('reduce', None)]:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block',
                             reduced_motion=('reduce' if nm == 'reduce' else 'no-preference'))
        if extra: ctx.add_init_script(extra)
        pg = ctx.new_page(); pg.goto(BASE + '/mobile.html#manual', wait_until='domcontentloaded'); pg.wait_for_timeout(1800)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
        st = J(pg.evaluate(TOP_STATE))
        if nm == 'red' and st:
            pg.screenshot(path=str(OUT / ('%s_totop_red_390.png' % TAG)))
        if nm == 'reduce' and st:
            pg.evaluate("()=>document.getElementById('toTop').click()"); pg.wait_for_timeout(180)
            st['afterClick180ms'] = J(pg.evaluate(TOP_STATE))
        rep['top_%s' % nm] = st
        print('TOP', nm, json.dumps(st, ensure_ascii=False)[:420], flush=True)
        ctx.close()
    # C. th scope
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    rep['th_planet'] = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('#planetTable th')]; return JSON.stringify({n:t.length, scope:t.filter(x=>x.getAttribute('scope')==='col').length, none:t.filter(x=>!x.getAttribute('scope')).map(x=>x.innerText.trim())});}"""))
    pg.evaluate("location.hash='#guide'"); pg.wait_for_timeout(900)
    rep['th_fail'] = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('.failure-table th')]; return JSON.stringify({n:t.length, scope:t.filter(x=>x.getAttribute('scope')==='col').length, none:t.filter(x=>!x.getAttribute('scope')).map(x=>x.innerText.trim())});}"""))
    print('TH', rep['th_planet'], rep['th_fail'], flush=True)
    ctx.close()
    # D. copy lengths (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    got = {}
    for st in ('live', 'today', 'catalog', 'calendar', 'sites', 'lab', 'manual'):
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(800 if st not in ('live', 'sites') else 1150)
        for k, v in J(pg.evaluate(COPY)).items():
            if k not in got and v: got[k] = v
    # constellation tab for conLead
    pg.evaluate("()=>{location.hash='#catalog';}"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const b=document.getElementById('tabConst'); if(b) b.click(); }"); pg.wait_for_timeout(600)
    for k, v in J(pg.evaluate(COPY)).items():
        if k not in got and v: got[k] = v
    rep['copy'] = {k: {'len': len(v), 'text': v} for k, v in got.items()}
    rep['copy_total'] = sum(len(v) for v in got.values())
    print('COPY', rep['copy_total'], {k: len(v) for k, v in got.items()}, flush=True)
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('measure_%s.json' % TAG)).write_text(json.dumps(rep, ensure_ascii=True, indent=1), encoding='utf-8')
print('DONE measure', TAG)
