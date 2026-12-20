#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = json.loads(pg.evaluate(r"""() => {
      const cats = [...document.querySelectorAll('#manual .mn-cats .mn-cat')].map(c => ({
        head: c.querySelector('.mn-cat-head').innerText.replace(/\s+/g,' ').trim(),
        rows: [...c.querySelectorAll('.mn-row')].map(r => r.querySelector('.mn-row-txt b').innerText.trim())
      }));
      const lead = document.querySelector('#manual .mn-row-lead') ? document.querySelector('#manual .mn-row-lead').querySelector('.mn-row-txt b').innerText.trim() : null;
      const allRows = document.querySelectorAll('#manual .mn-block .mn-row-lead, #manual .mn-cats .mn-row').length;
      const menuGroups = [...document.querySelectorAll('#moreMenu .more-group')].filter(g => g.querySelector('.more-title')).map(g => ({
        t: g.querySelector('.more-title').innerText.replace(/\s+/g,' ').trim(),
        rows: [...g.querySelectorAll('.more-item')].map(r => r.querySelector('.mi-txt b').innerText.replace(/\s+/g,' ').trim())
      }));
      return JSON.stringify({cats, lead, allRows, menuGroups, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
    }"""))
    print(json.dumps(d, ensure_ascii=False, indent=1))
    # click feedback row
    pg.evaluate("() => { const b=[...document.querySelectorAll('#manual .mn-cats .mn-row')].find(e=>/사용자 피드백/.test(e.innerText)); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    print('feedbackDrawer hidden?', pg.evaluate("() => { const d=document.getElementById('feedbackDrawer'); return d ? d.hidden : 'none'; }"))
    pg.evaluate("() => { if (window.Feedback) window.Feedback.close(true); }"); pg.wait_for_timeout(300)
    pg.evaluate("() => { const b=[...document.querySelectorAll('#manual .mn-cats .mn-row')].find(e=>/딥스카이 확장/.test(e.innerText)); if(b) b.click(); }")
    pg.wait_for_timeout(600)
    print('moreMenu hidden after deep row click?', pg.evaluate("() => document.getElementById('moreMenu').hidden"))
    print('errs', errs[:3])
    ctx.close(); br.close(); srv.shutdown()
