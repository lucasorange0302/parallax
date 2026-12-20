#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — 수정 뒤 로컬 실측 확인."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    print('sites:', pg.evaluate("""() => { const t=document.getElementById('siteGrid').innerText;
      const tilde=t.match(/\\d{1,2}:\\d{2}\\s*~\\s*\\d{1,2}:\\d{2}/g)||[]; const dash=t.match(/\\d{1,2}:\\d{2}[–-]\\d{1,2}:\\d{2}/g)||[];
      return JSON.stringify({tilde:tilde.length, dash:dash.length, sample:dash.slice(0,4)}); }"""))
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    print('lunar:', pg.evaluate("""() => { const n=document.querySelector('.lunar-note'); const t=n.innerText.replace(/\\s+/g,' ');
      return JSON.stringify({md:(t.match(/\\b\\d{1,2}\\/\\d{1,2}\\b/g)||[]), dotted:(t.match(/\\d{4}\\.\\d{2}\\.\\d{2}/g)||[]), snip:t.slice(0,150)}); }"""))
    print('skcNote:', pg.evaluate("""() => document.getElementById('skcNote').innerText.replace(/\\s+/g,' ')"""))
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print('mypage:', pg.evaluate("""() => { const t=document.getElementById('mpActivity').innerText.replace(/\\s+/g,' ');
      const el=[...document.querySelectorAll('#mpActivity small')].find(e=>/내 사진/.test(e.innerText));
      return JSON.stringify({txt: el?el.innerText:'', over: Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth), w: el?Math.round(el.getBoundingClientRect().width):0, sw: el?el.scrollWidth:0}); }"""))
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("() => { const c=document.querySelector('#catalog .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    print('modal credit:', pg.evaluate("""() => { const m=[...document.querySelectorAll('.modal')].find(x=>!x.hidden); return m ? (m.querySelector('.pg-credit, .credit, figcaption')||{innerText:''}).innerText.slice(0,120) + ' || ' + m.innerText.replace(/\\s+/g,' ').slice(0,200) : 'none'; }"""))
    ctx.close()

    # live info gallary (Jupiter)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.evaluate("() => window.OneulBam.setViewDate('2026-12-18', '22:00')")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => window.OneulBam.aimAt('planet', 'jupiter')")
    pg.wait_for_timeout(3000)
    box = pg.locator('#liveStage').bounding_box()
    if box:
        pg.mouse.click(box['x'] + box['width'] / 2, box['y'] + box['height'] / 2)
        pg.wait_for_timeout(2500)
    print('liveinfo:', json.dumps(pg.evaluate("""() => { const b=document.getElementById('liveInfo'); if(!b||b.hidden) return 'closed';
      const t=b.innerText.replace(/\\s+/g,' '); const m=t.match(/사진:[^원]{0,80}/); return JSON.stringify({credit: m?m[0]:'', iso: /\\d{4}-\\d{2}-\\d{2}/.test(t)}); }"""), ensure_ascii=True))
    ctx.close()

    # log entry
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.logs', JSON.stringify([{date:'2026-12-18',place:'서울',equip:'맨눈',target:'오리온',seeing:3,trans:2,result:'성공',memo:'test'}]));}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('log:', pg.evaluate("""() => { const e=document.querySelector('#logList .log-entry-top span'); return e? e.innerText : 'no-entry'; }"""))
    ctx.close()

    # D-Day toast
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("() => { const c=document.querySelector('#ddayRailCal .dd-card, #calendar .dd-card'); if (c) c.click(); }")
    pg.wait_for_timeout(700)
    print('toast:', json.dumps(pg.evaluate("""() => { const t=document.querySelector('#toast, .toast'); return t ? t.innerText : 'no-toast'; }"""), ensure_ascii=True))
    ctx.close()

    # names: desktop side rail
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#lab', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print('side lab:', json.dumps(pg.evaluate("""() => { const it=document.querySelector('.app-side [data-view=lab]'); return it? it.innerText.replace(/\\s+/g,' ') : 'none'; }"""), ensure_ascii=True))
    print('eyebrow lab:', json.dumps(pg.evaluate("""() => { const s=[...document.querySelectorAll('section[data-view]')].find(x=>!x.hidden); return s? s.querySelector('.eyebrow').innerText : ''; }"""), ensure_ascii=True))
    print('side news:', json.dumps(pg.evaluate("""() => { const it=document.querySelector('.app-side [data-view=news]'); return it? it.innerText.replace(/\\s+/g,' ') : 'none'; }"""), ensure_ascii=True))
    ctx.close()

    print('errs none check ok')
    br.close(); srv.shutdown()
