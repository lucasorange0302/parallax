#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — CDP 로 :hover / :active 를 **강제로** 걸어, 반응이 없는 조작을 정확히 셉니다.

  좌표로 누르는 방식은 스크롤·가림에 흔들려 오탐이 많았습니다(240개 중 105개).
  DevTools 프로토콜의 CSS.forcePseudoState 는 브라우저가 실제로 그 상태일 때의 스타일을
  그대로 돌려주므로, 화면 밖·가려진 요소도 정확히 잽니다.

  사용: python3 tools/x_1218v184_audit_state.py [base] [mobile|desktop]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else '').rstrip('/')
MODE = sys.argv[2] if len(sys.argv) > 2 else 'mobile'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

COLLECT = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '[]';
  const out = [];
  const seen = {};
  document.querySelectorAll('[data-st]').forEach(e => e.removeAttribute('data-st'));
  sec.querySelectorAll('a[href], button, summary, [role="button"], [tabindex="0"]').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 40 || r.height < 20) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || s.pointerEvents === 'none') return;
    if (el.disabled) return;
    const cls = (el.className || el.tagName).toString().split(' ')
      .filter(c => c && c !== 'is-active' && c !== 'is-on' && c !== 'is-open' && !c.startsWith('is-'))
      .slice(0, 2).join('.');
    if (!cls && el.tagName === 'A' && el.getAttribute('href') && el.getAttribute('href').startsWith('#')) return;
    const key = cls + '|' + Math.round(r.width / 10) + 'x' + Math.round(r.height / 10);
    if (seen[key]) { seen[key].n++; return; }
    seen[key] = {n: 1};
    out.push({cls: cls.slice(0, 36) || el.tagName, tag: el.tagName, key: key,
      t: (el.innerText || el.getAttribute('aria-label') || el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 26),
      w: Math.round(r.width), h: Math.round(r.height)});
    el.setAttribute('data-st', key);
  });
  return JSON.stringify(out.slice(0, 60));
}"""

STYLE = r"""key => {
  const el = document.querySelector('[data-st="' + CSS.escape(key) + '"]');
  if (!el) return null;
  const s = getComputedStyle(el);
  return JSON.stringify({tf: s.transform, op: s.opacity, bg: s.backgroundColor, bgi: s.backgroundImage,
    bc: s.borderTopColor, c: s.color, sh: s.boxShadow, fi: s.filter});
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    mob = MODE != 'desktop'
    vw = (390, 844) if mob else (1280, 900)
    pseudo = 'active' if mob else 'hover'
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=vw, mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        # 상태 측정은 전이를 끄고 '최종 상태'로 잽니다(전이 중간값에 흔들리지 않게).
        pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
        cdp = ctx.new_cdp_session(pg)
        cdp.send('DOM.enable')
        cdp.send('CSS.enable')

        def force(key, on):
            obj = cdp.send('Runtime.evaluate', {'expression': 'document.querySelector(\'[data-st="' +
                                                 key.replace('"', '\\"') + '"]\')'})['result']
            if not obj.get('objectId'):
                return None
            node = cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']
            try:
                cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': [pseudo] if on else []})
            except Exception:
                cdp.send('DOM.getDocument', {'depth': 0})
                node = cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']
                cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': [pseudo] if on else []})
            return node

        tot = flat = 0
        flats = []
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            cdp.send('DOM.getDocument', {'depth': 0})
            items = json.loads(pg.evaluate(COLLECT))
            n = nf = 0
            for it in items:
                b = pg.evaluate(STYLE, it['key'])
                if b is None:
                    continue
                node = force(it['key'], True)
                if node is None:
                    continue
                pg.wait_for_timeout(30)
                a = pg.evaluate(STYLE, it['key'])
                force(it['key'], False)
                if a is None:
                    continue
                bb, aa = json.loads(b), json.loads(a)
                diff = [k for k in bb if bb[k] != aa[k]]
                n += 1
                if not diff:
                    nf += 1
                    flats.append({'st': st, 'cls': it['cls'], 't': it['t'], 'size': '%dx%d' % (it['w'], it['h'])})
            tot += n
            flat += nf
            print('%-14s %2d/%2d 반응 없음' % (st, nf, n))
        print('\n총 %d · %s 에 반응 없음 %d (%.0f%%)' % (tot, pseudo, flat, 100.0 * flat / max(tot, 1)))
        for f in flats:
            print('   FLAT', json.dumps(f, ensure_ascii=False))
        print('errs', errs[:2])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
