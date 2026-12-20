#!/usr/bin/env python3
import collections, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
STYLE = """(el) => { const cs = getComputedStyle(el);
  return JSON.stringify({tr: cs.transform, op: cs.opacity, bg: cs.backgroundColor, col: cs.color, bc: cs.borderColor, bs: cs.boxShadow, fil: cs.filter}); }"""
LIST = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  vis.forEach(v => {
    if (v.closest('[hidden]')) return;
    v.querySelectorAll('button, a, [role=button], summary').forEach(e => {
      if (e.closest('[hidden]')) return;
      if (e.closest('details:not([open])') && e.tagName !== 'SUMMARY' && !e.closest('summary')) return;
      const r = e.getBoundingClientRect(); if (r.width < 6 || r.height < 6) return;
      const cs = getComputedStyle(e);
      if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
      const name = (e.getAttribute('aria-label') || e.innerText || '').replace(/\s+/g,' ').trim().slice(0,30);
      out.push({tag: e.tagName.toLowerCase(), cls: (e.className || '').toString().slice(0,50), name});
    });
  });
  return JSON.stringify(out);
}"""

class Force:
    def __init__(self, ctx, pg):
        self.pg, self.cdp = pg, ctx.new_cdp_session(pg)
        self.cdp.send('DOM.enable'); self.cdp.send('CSS.enable'); self.cdp.send('DOM.getDocument', {'depth': 0})
    def _node(self, expr):
        obj = self.cdp.send('Runtime.evaluate', {'expression': expr})['result']
        if not obj.get('objectId'): return None
        return self.cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']
    def set(self, node, pseudo):
        self.cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': [pseudo] if pseudo else []})

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
    F = Force(ctx, pg)
    noact = collections.Counter(); ex = collections.defaultdict(list); total = 0; noact_n = 0
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(650)
        rows = json.loads(pg.evaluate(LIST))
        for i, r in enumerate(rows):
            total += 1
            expr = "(function(){ const v=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden); const all=[]; v.forEach(x=>{ x.querySelectorAll('button,a,[role=button],summary').forEach(e=>{ if(e.closest('[hidden]')) return; if(e.closest('details:not([open])') && e.tagName!=='SUMMARY' && !e.closest('summary')) return; const rr=e.getBoundingClientRect(); if(rr.width<6||rr.height<6) return; const cs=getComputedStyle(e); if(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) return; all.push(e); }); }); return all[%d]; })()" % i
            node = F._node(expr)
            if not node: continue
            b = json.loads(pg.evaluate("(el) => { const cs=getComputedStyle(el); return JSON.stringify({tr: cs.transform, op: cs.opacity, bg: cs.backgroundColor, col: cs.color, bc: cs.borderColor, bs: cs.boxShadow}); }", pg.evaluate_handle(expr).as_element()))
            F.set(node, 'active')
            a = json.loads(pg.evaluate("(el) => { const cs=getComputedStyle(el); return JSON.stringify({tr: cs.transform, op: cs.opacity, bg: cs.backgroundColor, col: cs.color, bc: cs.borderColor, bs: cs.boxShadow}); }", pg.evaluate_handle(expr).as_element()))
            F.set(node, '')
            if b == a:
                noact_n += 1
                key = r['tag'] + '.' + (r['cls'].split(' ')[0] if r['cls'] else '')
                noact[key] += 1
                if len(ex[key]) < 3: ex[key].append((st, r['name']))
    print('total', total, 'no-active', noact_n)
    for k, v in noact.most_common(40):
        print(v, k, ex[k][:2])
    ctx.close(); br.close(); srv.shutdown()
