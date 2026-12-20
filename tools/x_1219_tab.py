import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, _ = T.open_page(br, base, 'mobile.html', '#spacearchive', viewport=(390,844), mobile=True)
    pg.wait_for_timeout(1200)
    print(pg.evaluate("""() => {
      const el = document.querySelector('#spacearchive .sa-meta') || document.body;
      const cs = getComputedStyle(el);
      const mk = (txt, tab) => { const s = document.createElement('span');
        s.style.font = cs.font; s.style.fontVariantNumeric = tab ? 'tabular-nums' : 'normal';
        s.textContent = txt; document.body.appendChild(s); const w = s.getBoundingClientRect().width; s.remove(); return Math.round(w*100)/100; };
      return JSON.stringify({font: cs.font, fv: cs.fontVariantNumeric,
        prop_1111: mk('1111', false), prop_8888: mk('8888', false),
        tab_1111: mk('1111', true), tab_8888: mk('8888', true),
        date_prop: mk('2013-11-23', false), date_tab: mk('2013-11-23', true)});
    }"""))
    br.close()
srv.shutdown()
