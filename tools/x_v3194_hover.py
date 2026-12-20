#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STYLE = """(sel) => { const e = document.querySelector(sel); if (!e) return '{}'; const cs = getComputedStyle(e);
  return JSON.stringify({tr: cs.transform, op: cs.opacity, bg: cs.backgroundColor, col: cs.color, bc: cs.borderColor, f: cs.fill, s: cs.stroke}); }"""
class Force:
    def __init__(self, ctx, pg):
        self.pg, self.cdp = pg, ctx.new_cdp_session(pg)
        self.cdp.send('DOM.enable'); self.cdp.send('CSS.enable'); self.cdp.send('DOM.getDocument', {'depth': 0})
    def _node(self, expr):
        obj = self.cdp.send('Runtime.evaluate', {'expression': expr})['result']
        if not obj.get('objectId'): return None
        return self.cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']
    def set(self, expr, pseudo):
        node = self._node(expr)
        if node is None: return False
        self.cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': [pseudo] if pseudo else []}); return True
    def diff(self, sel, pseudo):
        b = self.pg.evaluate(STYLE, sel)
        self.set('document.querySelector(%s)' % json.dumps(sel), pseudo)
        a = self.pg.evaluate(STYLE, sel)
        self.set('document.querySelector(%s)' % json.dumps(sel), '')
        bb, aa = json.loads(b), json.loads(a or '{}')
        return {k: (bb[k], aa.get(k)) for k in bb if bb[k] != aa.get(k)}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
    F = Force(ctx, pg)
    # map marker: force hover on the g, read child halo
        b = pg.evaluate("() => { const e=document.querySelector('#krMap .kr-pt .kr-halo'); const cs=getComputedStyle(e); return JSON.stringify({f: cs.fill, s: cs.stroke}); }")
        F.set("document.querySelector('#krMap .kr-pt')", 'hover')
        a = pg.evaluate("() => { const e=document.querySelector('#krMap .kr-pt .kr-halo'); const cs=getComputedStyle(e); return JSON.stringify({f: cs.fill, s: cs.stroke}); }")
        F.set("document.querySelector('#krMap .kr-pt')", '')
        print('kr-pt hover halo before', b, 'after', a)
    # mn-row hover
    pg.evaluate("() => { location.hash = '#manual'; }"); pg.wait_for_timeout(800)
    print('mn-row hover', F.diff('#manual a.mn-row', 'hover'))
    print('mn-row-lead hover', F.diff('#manual .mn-row-lead', 'hover'))
    # lf-tick hover
    pg.evaluate("() => { location.hash = '#plan'; }"); pg.wait_for_timeout(800)
    print('lf-tick hover', F.diff('#plan .lf-tick', 'hover'))
    ctx.close(); br.close(); srv.shutdown()
