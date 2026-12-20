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
    pg.wait_for_timeout(1300)
    d = json.loads(pg.evaluate(r"""() => {
      const cats = [...document.querySelectorAll('#manual .op-cat')].map(c => ({
        head: (c.querySelector('.op-cat-head') ? c.querySelector('.op-cat-head').innerText : '').replace(/\s+/g,' ').trim(),
        n: c.querySelectorAll('.op-row').length,
        rows: [...c.querySelectorAll('.op-row .op-txt b, .op-row b')].slice(0,30).map(b => b.innerText.trim()).slice(0,30)
      }));
      const mnRows = document.querySelectorAll('#manual .mn-cats .mn-row').length;
      const moreItems = document.querySelectorAll('#moreMenu .more-item').length;
      return JSON.stringify({cats, mnRows, moreItems});
    }"""))
    print(json.dumps(d, ensure_ascii=False)[:4000])
    ctx.close(); br.close(); srv.shutdown()
