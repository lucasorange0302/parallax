import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
JS = r"""(rootSel) => {
  const root = document.querySelector(rootSel); if (!root) return 'no-root';
  const btns = [...root.querySelectorAll('button, a')].filter(b => {
    const cs = getComputedStyle(b); const r = b.getBoundingClientRect();
    if (!r.width || r.height < 30) return false;
    if (cs.position !== 'absolute' && cs.position !== 'fixed') return false;
    const br = b.getBoundingClientRect();
    // only close-like buttons at top right
    return br.top - root.getBoundingClientRect().top < 120;
  });
  const out = [];
  for (const b of btns) {
    const br = b.getBoundingClientRect();
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) {
      const t = (n.nodeValue||'').trim(); if (!t) continue;
      const el = n.parentElement; if (el === b || b.contains(el) || el.closest('button')) continue;
      const cs = getComputedStyle(el); if (cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) continue;
      const rg = document.createRange(); rg.selectNodeContents(n);
      for (const r of rg.getClientRects()) {
        const ox = Math.min(r.right, br.right) - Math.max(r.left, br.left);
        const oy = Math.min(r.bottom, br.bottom) - Math.max(r.top, br.top);
        if (ox > 1 && oy > 1) out.push({btn: (b.className||b.id).slice(0,20), text: t.slice(0,24), cls: String(el.className).slice(0,20), ox: Math.round(ox), oy: Math.round(oy)});
      }
    }
  }
  return JSON.stringify(out.slice(0,6));
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(360,800,True),(390,844,True)]:
        def fresh(hash_, file='mobile.html'):
            ctx, pg, errs = T.open_page(br, BASE, file, hash_, viewport=(w,h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1600); return ctx, pg
        # lic
        ctx, pg = fresh('#today'); pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }"); pg.wait_for_timeout(600)
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }"); pg.wait_for_timeout(800)
        print(w,'lic', pg.evaluate(JS, '#licOverlay')); ctx.close()
        # obj modal
        ctx, pg = fresh('#catalog'); pg.evaluate("()=>{ const c=document.querySelector('.obj-card[data-obj]'); if(c) c.click(); }"); pg.wait_for_timeout(800)
        print(w,'obj', pg.evaluate(JS, '#modal')); ctx.close()
        # night card
        ctx, pg = fresh('#today'); pg.evaluate("()=>{ const b=document.getElementById('btnNightCard'); if(b) b.click(); }"); pg.wait_for_timeout(800)
        print(w,'night', pg.evaluate(JS, '#nightCardModal')); ctx.close()
        # news
        ctx, pg = fresh('#news'); pg.evaluate("()=>{ const c=document.querySelector('.news-card'); if(c) c.click(); }"); pg.wait_for_timeout(800)
        print(w,'news', pg.evaluate(JS, '#newsModal')); ctx.close()
        # sa modal
        ctx, pg = fresh('#spacearchive'); pg.wait_for_timeout(500); pg.evaluate("()=>{ const c=document.querySelector('.sa-card'); if(c) c.click(); }"); pg.wait_for_timeout(800)
        print(w,'sa', pg.evaluate(JS, '#spaceModal')); ctx.close()
        # auth modal?
        ctx, pg = fresh('#mypage'); pg.wait_for_timeout(500)
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('#mypage button')].find(x=>/로그인/.test(x.innerText)); if(b) b.click(); }"); pg.wait_for_timeout(700)
        print(w,'auth', pg.evaluate(JS, '#authModal, .au-modal, [id*=auth]')); ctx.close()
    br.close()
