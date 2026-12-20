#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STYLE = """(sel) => { const e = document.querySelector(sel); if (!e) return '{}'; const cs = getComputedStyle(e);
  return JSON.stringify({tr: cs.transform, op: cs.opacity, bg: cs.backgroundColor, col: cs.color, bc: cs.borderColor}); }"""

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
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
    F = Force(ctx, pg)
    rows = pg.evaluate("() => [...document.querySelectorAll('#manual .mn-row, #manual .mn-step, #manual .mn-tab')].map((e,i) => ({i, tag: e.tagName, t: e.innerText.replace(/\\s+/g,' ').slice(0,24)}))")
    print('rows', json.dumps(rows, ensure_ascii=True)[:1000])
    for i, r in enumerate(rows):
        sel = '#manual .mn-row:nth-of-type(%d)' % 0
    # specific selectors
    for sel in ['#manual a.mn-row', '#manual button.mn-row', '#manual a.mn-step', '#manual a.mn-tab', '#manual button.mn-tab',
                '#manual a.mn-row .mn-row-txt b', '#manual .more-item', '#manual .mn-step']:
        try:
            d = F.diff(sel, 'active')
            print(sel, 'active diff:', d)
        except Exception as e:
            print(sel, 'err', str(e)[:80])
    ctx.close(); br.close(); srv.shutdown()
