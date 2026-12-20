#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.215 before/after 실측 — ① 체크 줄 44px · ② sens/lb aria-pressed · ③ heroLive 알림 · ④ 문구 10줄."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
IDLE = int(sys.argv[3]) if len(sys.argv) > 3 else 65
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3215'); OUT.mkdir(parents=True, exist_ok=True)
J = lambda x: json.loads(x) if isinstance(x, str) else x

CHK = r"""() => {
  const out = {inline: [], item: [], small: 0};
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('label.check-inline').forEach(l => { if (l.closest('[hidden]')) return; const r = l.getBoundingClientRect(); if (r.width<4) return;
    out.inline.push({t: l.innerText.trim().slice(0,16), w: Math.round(r.width), h: Math.round(r.height), top: Math.round(r.top)});
    if (r.height < 44) out.small++; });
  vis.querySelectorAll('label.check-item').forEach(l => { if (l.closest('[hidden]')) return; const r = l.getBoundingClientRect(); if (r.width<4) return;
    const inp = l.querySelector('input'); const ir = inp ? inp.getBoundingClientRect() : null;
    if (out.item.length < 3) out.item.push({t: l.innerText.trim().slice(0,16), w: Math.round(r.width), h: Math.round(r.height), box: ir ? Math.round(ir.height) : null});
    if (r.height < 44) out.small++; });
  out.nItem = vis.querySelectorAll('label.check-item').length;
  out.nInline = out.inline.length;
  return JSON.stringify(out);
}"""

COPY = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; const out = {};
  if (!vis) return JSON.stringify(out);
  const pick = (k, sel, needle) => { const e = [...vis.querySelectorAll(sel)].find(x => !x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if (e) out[k] = (e.innerText||'').replace(/\s+/g,' ').trim(); };
  pick('planetLegend', '#planetTable', '출 = 뜨는 시각'); pick('planetFoot', 'p.panel-foot', '출 = 뜨는 시각');
  pick('catalogSub', '.section-sub', '13만 5천 종'); pick('krmapFoot', 'p.krmap-foot', '관측 지수');
  pick('msNote', 'p.ms-note', '사진은 올릴 때'); pick('findTip1', 'p.mn-find-tip', '위쪽 탭으로');
  pick('findTip2', 'p.mn-find-tip', '기능 찾기'); pick('licLead', 'p.mn-lic-lead', '비상업적 학습');
  pick('liveSub', '.section-sub', '방위·고도로 그립니다');
  const op = [...document.querySelectorAll('#manual .op-item')];
  const low = op.find(x => (x.innerText||'').includes('지금은 낮')); if (low) out.lowSun = (low.innerText||'').replace(/\s+/g,' ').trim();
  const art = op.find(x => (x.innerText||'').includes('사신수')); if (art) out.conArt = (art.innerText||'').replace(/\s+/g,' ').trim();
  return JSON.stringify(out);
}"""

rep = {'base': BASE, 'tag': TAG}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # ① 체크 줄
    rep['chk'] = {}
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#calendar', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        r = {}
        for st in ('calendar', 'catalog', 'sites', 'plan'):
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(800 if st != 'sites' else 1100)
            r[st] = J(pg.evaluate(CHK))
            if st == 'plan':
                pg.evaluate("()=>{ const l=document.querySelector('#plan label.check-item'); if(l) l.scrollIntoView({block:'center'}); }")
                pg.wait_for_timeout(250)
                pg.screenshot(path=str(OUT / ('%s_plan_check_%d.png' % (TAG, w))))
        r['errs'] = errs[:2]
        rep['chk'][str(w)] = r
        print('CHK', w, json.dumps({k: {kk: vv for kk, vv in v.items() if kk in ('small', 'nItem', 'nInline', 'item', 'inline')} for k, v in r.items() if isinstance(v, dict)}, ensure_ascii=False)[:1000], flush=True)
        ctx.close()

    # ② sens-btn · lb-chip aria-pressed (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    rep['live_before_click'] = J(pg.evaluate("""()=>JSON.stringify({
      sens:[...document.querySelectorAll('.sens-btn')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-on')})),
      lb:[...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>({t:b.innerText.trim().slice(0,12), p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-on')}))
    })"""))
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }")
    pg.wait_for_timeout(500)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('.sens-btn')].find(x=>x.innerText.trim()==='부드럽게'); if(b) b.click(); }")
    pg.wait_for_timeout(300)
    rep['sens_after_click'] = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('.sens-btn')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-on')})))"""))
    pg.evaluate("()=>{ const b=document.querySelector('#liveControls'); if(b) b.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(250)
    pg.screenshot(path=str(OUT / ('%s_live_sens_390.png' % TAG)))
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#liveBestRow .lb-chip')][1]; if(b) b.click(); }")
    pg.wait_for_timeout(450)
    rep['lb_after_click'] = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>({t:b.innerText.trim().slice(0,12), p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-on')})))"""))
    rep['live_errs'] = errs[:2]
    print('LIVE', json.dumps({k: rep[k] for k in ('live_before_click', 'sens_after_click', 'lb_after_click')}, ensure_ascii=False)[:1200], flush=True)
    ctx.close()

    # ③ heroLive — 390 오늘 밤
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    rep['hero_init'] = J(pg.evaluate("""()=>{ const hs=document.getElementById('heroSummary'); const hl=document.getElementById('heroLive');
      const info = hl ? (()=>{ const cs=getComputedStyle(hl); const r=hl.getBoundingClientRect(); return {role:hl.getAttribute('role'), live:hl.getAttribute('aria-live'), atomic:hl.getAttribute('aria-atomic'), clip:cs.clip, clipPath:cs.clipPath, w:Math.round(r.width), h:Math.round(r.height), text:hl.textContent}; })() : null;
      const out = {summaryLive: hs.getAttribute('aria-live'), basisLive: document.getElementById('heroScoreBasis').getAttribute('aria-live'), live: info, date: document.getElementById('summaryDate').textContent};
      return JSON.stringify(out); }"""))
    pg.evaluate("""()=>{ window.__hlM=0; window.__sdM=0; window.__hsM=0;
      const hl=document.getElementById('heroLive'); const sd=document.getElementById('summaryDate'); const hs=document.getElementById('heroSummary');
      if(hl) new MutationObserver(ms=>{ window.__hlM+=ms.length; }).observe(hl,{subtree:true,childList:true,characterData:true});
      new MutationObserver(ms=>{ window.__sdM+=ms.length; }).observe(sd,{subtree:true,childList:true,characterData:true});
      new MutationObserver(ms=>{ window.__hsM+=ms.length; }).observe(hs,{subtree:true,childList:true,characterData:true,attributes:true});
    }""")
    pg.wait_for_timeout(IDLE * 1000)
    rep['hero_idle'] = J(pg.evaluate("""()=>JSON.stringify({hlM:window.__hlM, sdM:window.__sdM, hsM:window.__hsM, date:document.getElementById('summaryDate').textContent, live:(document.getElementById('heroLive')||{}).textContent||null})"""))
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#quickActions .qa-btn')].find(x=>x.innerText.includes('이번 주말')); if(b) b.click(); }""")
    pg.wait_for_timeout(1300)
    rep['hero_after_weekend'] = J(pg.evaluate("""()=>JSON.stringify({hlM:window.__hlM, sdM:window.__sdM, hsM:window.__hsM, date:document.getElementById('summaryDate').textContent, live:(document.getElementById('heroLive')||{}).textContent||null})"""))
    pg.evaluate("""()=>{ const t=document.getElementById('timeInput'); if(t){ t.value='22:00'; t.dispatchEvent(new Event('change',{bubbles:true})); } }""")
    pg.wait_for_timeout(1100)
    rep['hero_after_time'] = J(pg.evaluate("""()=>JSON.stringify({date:document.getElementById('summaryDate').textContent, live:(document.getElementById('heroLive')||{}).textContent||null})"""))
    rep['hero_errs'] = errs[:2]
    print('HERO', json.dumps({k: rep[k] for k in ('hero_init', 'hero_idle', 'hero_after_weekend', 'hero_after_time')}, ensure_ascii=False)[:1400], flush=True)
    ctx.close()

    # ④ 문구 10줄
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    got = {}
    for st in ('today', 'catalog', 'sites', 'plan', 'skymap', 'live', 'manual', 'calendar', 'mysky'):
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
        pg.wait_for_timeout(800 if st not in ('skymap', 'sites') else 1100)
        if st == 'catalog':
            pg.evaluate("()=>{ const b=document.querySelector('#tabObjects'); if(b) b.click(); }"); pg.wait_for_timeout(700)
        if st == 'manual':
            pg.evaluate("()=>{ const d=[...document.querySelectorAll('#manual details')]; d.forEach(x=>x.open=true); }"); pg.wait_for_timeout(400)
        for k, v in J(pg.evaluate(COPY)).items():
            if k not in got and v: got[k] = v
    rep['copy'] = {k: {'len': len(v), 'text': v} for k, v in got.items()}
    print('COPY', json.dumps({k: len(v) for k, v in got.items()}, ensure_ascii=False), flush=True)
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('measure_%s.json' % TAG)).write_text(json.dumps(rep, ensure_ascii=True, indent=1), encoding='utf-8')
print('DONE measure', TAG)
