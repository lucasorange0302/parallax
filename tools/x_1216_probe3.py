#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 계측 — 첫 방문 안내와 라이브 무대의 자리, 쿠키 글자 감지 실험."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

PROBE = r"""() => {
  const r = e => { if (!e) return null; const b = e.getBoundingClientRect();
    return {x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height),
            b: Math.round(b.bottom), r: Math.round(b.right), pos: getComputedStyle(e).position,
            z: getComputedStyle(e).zIndex, disp: getComputedStyle(e).display}; };
  const fv = document.getElementById('firstVisit');
  const wrap = document.querySelector('.first-visit-wrap');
  const stage = document.getElementById('liveStage');
  const hud = document.querySelector('.live-hud-top');
  const sec = document.querySelector('main > section[data-view="live"]');
  return JSON.stringify({
    scrollY: Math.round(window.pageYOffset),
    vh: window.innerHeight, vw: window.innerWidth,
    fv: r(fv), fvHidden: fv ? fv.hidden : null, wrap: r(wrap), wrapDisp: wrap ? getComputedStyle(wrap).display : null,
    stage: r(stage), hud: r(hud), sec: r(sec),
    liveTop: getComputedStyle(document.documentElement).getPropertyValue('--live-top'),
    mainTop: r(document.querySelector('main'))
  });
}"""

CARET = r"""(pts) => {
  const out = [];
  for (const [x, y] of pts) {
    let rng = null;
    if (document.caretRangeFromPoint) rng = document.caretRangeFromPoint(x, y);
    let info = { x, y, text: null, rect: null, font: null };
    if (rng && rng.startContainer && rng.startContainer.nodeType === 3) {
      const node = rng.startContainer, off = rng.startOffset;
      info.text = node.nodeValue.slice(Math.max(0, off - 1), off + 1);
      const rg = document.createRange();
      const a = Math.max(0, Math.min(node.nodeValue.length - 1, off));
      rg.setStart(node, a); rg.setEnd(node, Math.min(node.nodeValue.length, a + 1));
      const b = rg.getBoundingClientRect();
      info.rect = { x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height) };
      const pe = node.parentElement; info.font = pe ? getComputedStyle(pe).fontSize + '/' + getComputedStyle(pe).lineHeight + ' ' + pe.className : null;
      info.inside = b.width > 0 && x >= b.x - 1 && x <= b.right + 1 && y >= b.y - 1 && y <= b.bottom + 1;
    }
    out.push(info);
  }
  return JSON.stringify(out);
}"""


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
            print('LIVE', pg.evaluate(PROBE))
            pg.evaluate("location.hash='#records'")
            pg.wait_for_timeout(1500)
            print('RECORDS', pg.evaluate(PROBE))
            # 쿠키 없애고 그 자리에서 caretRangeFromPoint 실험
            pg.evaluate("const c=document.getElementById('cookieFloat'); if(c) c.style.display='none'")
            pg.wait_for_timeout(300)
            box = pg.evaluate("""() => { const e=document.querySelector('#records .rec-lead')||document.querySelector('#records p');
              const b=e.getBoundingClientRect(); return JSON.stringify({x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height),t:e.textContent.slice(0,60)}); }""")
            print('TEXTBOX', box)
            b = json.loads(box)
            pts = []
            for dy in range(0, min(b['h'], 200), 12):
                pts.append([b['x'] + b['w'] - 4, b['y'] + dy])
            pts += [[5, b['y'] + 10], [b['x'] - 30, b['y'] + 10]]
            print('CARET', pg.evaluate(CARET, pts))
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
