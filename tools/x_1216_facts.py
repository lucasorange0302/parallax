#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""오늘 밤 카드의 칸 이름·값을 그대로 읽어 오는 계측."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

PROBE = r"""() => {
  const pick = (sel) => { const e = document.querySelector(sel); return e ? (e.innerText || '').replace(/\n+/g, ' | ') : null; };
  const grid = [...document.querySelectorAll('#today .oc-facts > div, #today .nc-facts > div, #today dl > div')]
    .map(d => (d.innerText || '').replace(/\n+/g, ' = '));
  const all = [...document.querySelectorAll('#today *')];
  const facts = all.filter(e => e.children.length <= 2 && /h\b|시간|시각/.test(e.textContent || '') &&
    (e.className || '').toString().match(/fact|oc-|nc-/)).slice(0, 40)
    .map(e => e.className + ' :: ' + (e.innerText || '').replace(/\n+/g, ' = '));
  return JSON.stringify({ grid: grid, facts: facts,
    card: pick('#nightCard'), score: pick('#today .oc-score, #today .nc-score') });
}"""


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;}catch(e){}")
            pg.wait_for_timeout(2500)
            out = json.loads(pg.evaluate(PROBE))
            print(json.dumps(out, ensure_ascii=False, indent=1)[:4000])
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
