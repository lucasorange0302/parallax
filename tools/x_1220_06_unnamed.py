import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  const nameOf = el => (el.getAttribute('aria-label') || el.innerText || el.getAttribute('title') || el.getAttribute('alt') || '').trim();
  vis.querySelectorAll('button, a[href], input:not([type=hidden]), select, textarea, [role=button], [tabindex]').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    if (!nameOf(el) && el.type !== 'checkbox' && el.type !== 'radio') {
      const lab = el.id ? document.querySelector('label[for="' + el.id + '"]') : (el.closest('label'));
      if (!(lab && (lab.innerText || '').trim())) {
        const prev = el.previousElementSibling ? (el.previousElementSibling.innerText || el.previousElementSibling.tagName).slice(0,40) : '';
        out.push({tag: el.tagName, type: el.type||'', id: el.id, ph: el.placeholder||'', aria: el.getAttribute('aria-label')||'', cls: (el.className||'').toString().slice(0,26),
          parentCls: (el.parentElement.className||'').toString().slice(0,30), prev: prev.replace(/\s+/g,' '), valid: el.checkValidity ? el.checkValidity() : null,
          req: el.required, html: el.outerHTML.slice(0, 260)});
      }
    }
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#plan', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for st in ['plan','guide','lab']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st); pg.wait_for_timeout(700)
        rows = json.loads(pg.evaluate(JS))
        print('==', st, len(rows))
        for r in rows: print(json.dumps(r, ensure_ascii=False)[:420])
    ctx.close(); br.close()
