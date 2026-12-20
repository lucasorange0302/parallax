#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for mob, w, h, path in [(True, 390, 844, 'mobile.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1200)
        pg.click('#tabMore'); pg.wait_for_timeout(600)
        d = json.loads(pg.evaluate(r"""() => {
          const m = document.getElementById('moreMenu');
          const groups = [...m.querySelectorAll('.more-group')].map(g => ({
            title: (g.querySelector('.more-title') ? g.querySelector('.more-title').innerText : '').replace(/\s+/g,' ').trim(),
            items: [...g.querySelectorAll('.more-item')].map(e => e.innerText.replace(/\s+/g,' ').trim().slice(0,40))}));
          const all = [...m.querySelectorAll('.more-item')].map(e => e.innerText.replace(/\s+/g,' ').trim().slice(0,40));
          return JSON.stringify({groups, n: all.length});
        }"""))
        print(w, json.dumps(d, ensure_ascii=False))
        # manual 더보기 주요 기능 section items
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        pg.evaluate("() => { location.hash = '#manual'; }"); pg.wait_for_timeout(900)
        m = json.loads(pg.evaluate(r"""() => {
          const v = document.getElementById('manual');
          const sec = [...v.querySelectorAll('h2, h3, .sec-title, .mn-h')].find(e => /더보기 주요 기능/.test(e.innerText));
          const box = sec ? sec.closest('div, section') : null;
          const rows = box ? [...box.querySelectorAll('button, a')].map(e => e.innerText.replace(/\s+/g,' ').trim().slice(0,50)).filter(Boolean) : [];
          return JSON.stringify({found: !!sec, head: sec ? sec.innerText.replace(/\s+/g,' ').trim() : '', rows});
        }"""))
        print(w, 'MANUAL', json.dumps(m, ensure_ascii=False)[:1500])
        ctx.close()
    br.close(); srv.shutdown()
