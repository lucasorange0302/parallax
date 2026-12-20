import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = r"""() => {
  const cols = [...document.querySelectorAll('.cc-col')].map(c => ({
    h: (c.querySelector('.cc-h')||{}).innerText, num: (c.querySelector('.cc-n')||c.querySelector('.cc-num')||{}).innerText,
    txt: c.innerText.replace(/\n/g,'|'),
    t: c.getAttribute('title')||'', abs: c.getAttribute('data-abs')
  }));
  const scores = [...document.querySelectorAll('.cc-sc')].map(s => ({t: s.innerText, abs: s.getAttribute('data-abs'), title: s.getAttribute('title')||'', aria: s.getAttribute('aria-label')||'', cls: s.className}));
  const chart = document.querySelector('.cloud-chart, #cloudChart, .cc-scores');
  return JSON.stringify({cols, scores: scores.slice(0,20), html: chart ? chart.parentElement.className : ''});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    print(pg.evaluate(JS)[:3000])
    print(pg.evaluate("document.getElementById('bestTime') ? document.getElementById('bestTime').innerText : [...document.querySelectorAll('#today *')].filter(e=>/가장 좋은 관측/.test(e.innerText||'')).pop().parentElement.innerText"))
    ctx.close(); br.close(); srv.shutdown()
