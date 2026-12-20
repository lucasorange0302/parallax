#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.199 사전 실측값: Bortle .0 · 기록관 배 · 22:00로 · 월령 · 작은 글자/조작 · 라이브 퀵줄 360."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    for W, H in [(390, 844), (360, 800), (1280, 800)]:
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#sites', viewport=(W, H), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        r1 = pg.evaluate(r"""() => {
          const xs=[...document.querySelectorAll('#siteGrid .site-bortle')].map(e=>e.textContent.trim());
          return JSON.stringify({n:xs.length, dot0:xs.filter(t=>/\.0 /.test(t)).length, dec:xs.filter(t=>/\.[1-9] /.test(t)).length, sample:xs.slice(0,3)});
        }""")
        print('\n== %dx%d sites' % (W, H), r1)
        ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    r2 = pg.evaluate(r"""() => {
      const xs=[...document.querySelectorAll('#records .rec-value')].slice(0,8).map(e=>{
        const r=e.getBoundingClientRect();
        return {t:e.innerText.replace(/\s+/g,' ').trim(), w:Math.round(r.width), h:Math.round(r.height)};
      });
      const over=Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth);
      return JSON.stringify({xs, over});
    }""")
    print('== 390 records rec-value', r2)
    ctx.close()
    # today/daynote/moon summary + live quick at 360
    for W, H in [(390, 844), (360, 800)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(W, H), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        r3 = pg.evaluate(r"""() => {
          const b=document.getElementById('btnNight22'); const br_=b?b.getBoundingClientRect():null;
          const m=document.getElementById('heroMoonPct'); const mr=m?m.getBoundingClientRect():null;
          const day=document.getElementById('dayNote'); const dr=day?day.getBoundingClientRect():null;
          return JSON.stringify({btn:b?b.innerText.trim():'', btnW:br_?Math.round(br_.width):0, btnH:br_?Math.round(br_.height):0,
            moon:m?m.innerText.trim():'', moonW:mr?Math.round(mr.width):0, moonH:mr?Math.round(mr.height):0,
            dayH:dr?Math.round(dr.height):0, dayVis:day?!day.hidden:false, dayRight:dr?Math.round(dr.right):0,
            over:Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth)});
        }""")
        print('== %d today' % W, r3)
        pg.evaluate("location.hash='#live'"); pg.wait_for_timeout(1500)
        r4 = pg.evaluate(r"""() => {
          const q=document.querySelector('.live-quick'); const qr=q?q.getBoundingClientRect():null;
          const bs=[...document.querySelectorAll('.live-quick .lq-btn')].map(b=>{const r=b.getBoundingClientRect();return {t:(b.innerText||'').trim(), w:Math.round(r.width*10)/10, h:Math.round(r.height*10)/10, r:Math.round(r.right), fs:getComputedStyle(b).fontSize};});
          const nm=document.querySelector('.lc-name'); const nr=nm?nm.getBoundingClientRect():null;
          return JSON.stringify({q:{w:qr?Math.round(qr.width):0, r:qr?Math.round(qr.right):0, h:qr?Math.round(qr.height):0}, bs, over:Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth),
            lcName: nm?{w:Math.round(nr.width*10)/10, h:Math.round(nr.height*10)/10, t:nm.innerText.trim()}:null});
        }""")
        print('== %d live-quick' % W, r4)
        pg.evaluate("location.hash='#today'"); pg.wait_for_timeout(1400)
        r5 = pg.evaluate(r"""() => {
          const xs=[...document.querySelectorAll('.hour-obj')].map(e=>{const r=e.getBoundingClientRect(); return {t:e.innerText.trim().slice(0,10), w:Math.round(r.width*10)/10, h:Math.round(r.height*10)/10};});
          const ticks=[...document.querySelectorAll('#plan .lf-tick')].map(e=>{const r=e.getBoundingClientRect(); return {w:Math.round(r.width*10)/10, h:Math.round(r.height*10)/10};});
          return JSON.stringify({hours:xs.length, hourH:[...new Set(xs.map(x=>x.h))], hourSample:xs.slice(0,2)});
        }""")
        print('== %d hour-obj' % W, r5)
        pg.evaluate("location.hash='#plan'"); pg.wait_for_timeout(1100)
        r6 = pg.evaluate(r"""() => {
          const ticks=[...document.querySelectorAll('.lf-tick')].map(e=>{const r=e.getBoundingClientRect(); return {w:Math.round(r.width*10)/10, h:Math.round(r.height*10)/10, l:Math.round(r.left), r:Math.round(r.right)};});
          const box=document.querySelector('.lf-scale-ticks'); const br_=box?box.getBoundingClientRect():null;
          const sec=document.querySelector('#plan .lf-scale'); const sr=sec?sec.getBoundingClientRect():null;
          return JSON.stringify({n:ticks.length, t0:ticks[0], t1:ticks[1], t4:ticks[4], box: br_?{l:Math.round(br_.left),r:Math.round(br_.right),h:Math.round(br_.height)}:null,
            scale: sr?{l:Math.round(sr.left),r:Math.round(sr.right)}:null, over:Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth)});
        }""")
        print('== %d lf-tick' % W, r6)
        ctx.close()
    # tilde + notices header
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('== notices stats', pg.evaluate("() => document.getElementById('ntStats').innerText.trim()"))
    ctx.close()
    if srv: srv.shutdown()
    br.close()
