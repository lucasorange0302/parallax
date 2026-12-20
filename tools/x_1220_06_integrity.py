import json, sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
JS = r"""() => {
  const bad = [];
  const ids = new Set([...document.querySelectorAll('[id]')].map(e => e.id));
  document.querySelectorAll('[aria-controls],[aria-labelledby],[aria-describedby],[list],[for]').forEach(el => {
    const attrs = ['aria-controls','aria-labelledby','aria-describedby','list','for'];
    attrs.forEach(a => { const v = el.getAttribute(a); if (!v) return;
      v.split(/\s+/).forEach(id => { if (!ids.has(id)) bad.push({a, id, tag: el.tagName, cls: (el.className||'').toString().slice(0,24)}); }); });
  });
  const emptyBtn = [...document.querySelectorAll('button')].filter(b => !(b.innerText||'').trim() && !b.getAttribute('aria-label') && !b.getAttribute('title') && b.getClientRects().length).map(b => b.id || b.className.toString().slice(0,26));
  const emptyA = [...document.querySelectorAll('a[href]')].filter(a => !(a.innerText||'').trim() && !a.getAttribute('aria-label') && !a.getAttribute('title') && a.getClientRects().length).map(a => (a.getAttribute('href')||'').slice(0,30));
  const imgNoAlt = [...document.querySelectorAll('img')].filter(i => !i.hasAttribute('alt') && i.getClientRects().length).length;
  const dupIds = (() => { const c={}; document.querySelectorAll('[id]').forEach(e => { c[e.id]=(c[e.id]||0)+1; }); return Object.entries(c).filter(x=>x[1]>1).map(x=>x[0]); })();
  return JSON.stringify({bad: bad.slice(0,20), emptyBtn, emptyA, imgNoAlt, dupIds});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.wait_for_timeout(1800)
    print(pg.evaluate(JS))
    ctx.close(); br.close()
