import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

SCAN = r"""() => {
  // find visible fixed overlays
  const roots = [];
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.position !== 'fixed' || cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) continue;
    if (el.hidden) continue;
    const r = el.getBoundingClientRect(); if (r.width < 40 || r.height < 40) continue;
    roots.push(el);
  }
  const top = roots.filter(e => !roots.some(o => o !== e && o.contains(e)));
  const out = [];
  const els = document.querySelectorAll('button, a[href], [role="button"], input:not([type=hidden]), select, summary, [tabindex], [onclick], label');
  for (const el of els) {
    const root = top.find(t => t.contains(el)); if (!root) continue;
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    let n = el, hid = false; while (n && n !== document.body) { if (n.hidden) { hid = true; break; } n = n.parentElement; } if (hid) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    if (r.width >= 44 && r.height >= 44) continue;
    el.scrollIntoView({block:'center', inline:'nearest', behavior:'instant'});
    const rr = el.getBoundingClientRect();
    const cx = rr.left + rr.width/2, cy = rr.top + rr.height/2;
    if (cx < 0 || cy < 0 || cx > innerWidth || cy > innerHeight) continue;
    const hit = (dx, dy) => { const e = document.elementFromPoint(cx+dx, cy+dy);
      return !!e && (e === el || el.contains(e) || e.contains(el) || (e.closest && el.closest('label') && e.closest('label') === el.closest('label'))); };
    const h = {l:hit(-19,0), r:hit(19,0), t:hit(0,-19), b:hit(0,19)};
    if (h.l && h.r && h.t && h.b) continue;
    out.push({tag: el.tagName, cls: String(el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className).slice(0,30),
      t: (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || el.getAttribute('placeholder') || '').trim().replace(/\s+/g,' ').slice(0,24),
      w: Math.round(rr.width), h: Math.round(rr.height), hit: '' + (h.l?'L':'.')+(h.r?'R':'.')+(h.t?'T':'.')+(h.b?'B':'.'), root: String(root.id || root.className).slice(0,24)});
  }
  return JSON.stringify({roots: top.map(t => (t.id || t.className || t.tagName) + ':' + Math.round(t.getBoundingClientRect().width) + 'x' + Math.round(t.getBoundingClientRect().height)), found: out});
}"""

def scan(pg, label):
    r = json.loads(pg.evaluate(SCAN))
    print('OVERLAY', label, 'roots', r['roots'][:3], 'found', len(r['found']), json.dumps(r['found'][:8], ensure_ascii=False)[:700], flush=True)
    return r

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    allres = {}
    def fresh(hash_, file='mobile.html'):
        ctx, pg, errs = T.open_page(br, BASE, file, hash_, viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        return ctx, pg, errs

    # 1 detail modal
    ctx, pg, errs = fresh('#catalog')
    pg.evaluate("()=>{ const c=document.querySelector('.obj-card[data-obj]'); if(c) c.click(); }")
    pg.wait_for_timeout(900); allres['objModal'] = scan(pg, 'objModal'); ctx.close()

    # 2 more menu
    ctx, pg, errs = fresh('#today')
    pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
    pg.wait_for_timeout(700); allres['moreMenu'] = scan(pg, 'moreMenu')
    # 3 license
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
    pg.wait_for_timeout(900); allres['license'] = scan(pg, 'license'); ctx.close()

    # 4 share
    ctx, pg, errs = fresh('#today')
    pg.evaluate("()=>{ const b=document.getElementById('btnShareTop') || document.querySelector('[data-share-open]'); if(b) b.click(); }")
    pg.wait_for_timeout(800); allres['share'] = scan(pg, 'share'); ctx.close()

    # 5 night card
    ctx, pg, errs = fresh('#today')
    pg.evaluate("()=>{ const b=document.getElementById('btnNightCard'); if(b) b.click(); }")
    pg.wait_for_timeout(900); allres['nightCard'] = scan(pg, 'nightCard'); ctx.close()

    # 6 news detail
    ctx, pg, errs = fresh('#news')
    pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const c=document.querySelector('.news-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900); allres['newsModal'] = scan(pg, 'newsModal'); ctx.close()

    # 7 notices detail
    ctx, pg, errs = fresh('#notices')
    pg.evaluate("()=>{ const c=document.querySelector('.nt-card'); if(c) c.click(); }")
    pg.wait_for_timeout(800); allres['noticeModal'] = scan(pg, 'noticeModal'); ctx.close()

    # 8 space archive detail
    ctx, pg, errs = fresh('#spacearchive')
    pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const c=document.querySelector('.sa-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900); allres['saModal'] = scan(pg, 'saModal'); ctx.close()

    # 9 site detail
    ctx, pg, errs = fresh('#sites')
    pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const c=document.querySelector('.krl-item'); if(c) c.click(); }")
    pg.wait_for_timeout(800); allres['siteModal'] = scan(pg, 'siteModal'); ctx.close()

    # 10 glossary tooltip
    ctx, pg, errs = fresh('#glossary')
    pg.evaluate("()=>{ const c=document.querySelector('#glossary .term[data-tip]'); if(c) c.click(); }")
    pg.wait_for_timeout(600); allres['glossaryTip'] = scan(pg, 'glossaryTip'); ctx.close()

    br.close()
print('done')
