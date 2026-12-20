#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""print에서 쪽 전체를 칠하는 상자(고정 레이어)와 D-Day 줄 클래스 찾기."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

JS = r"""() => {
  const out = [];
  [...document.querySelectorAll('*')].forEach(e => {
    const cs = getComputedStyle(e);
    const r = e.getBoundingClientRect();
    const fixedish = cs.position === 'fixed' || cs.position === 'sticky';
    const full = r.width >= window.innerWidth - 2;
    if ((fixedish || (full && cs.backgroundImage !== 'none')) && r.height > 20)
      out.push({tag: e.tagName, c: (e.className || '').toString().slice(0, 34), pos: cs.position,
                bg: cs.backgroundColor, img: cs.backgroundImage.slice(0, 46), h: Math.round(r.height)});
  });
  const rail = document.querySelector('#ddayRail') || document.querySelector('.dday-rail');
  return JSON.stringify({layers: out.slice(0, 14), rail: rail ? rail.className : null,
    railTag: rail ? rail.tagName : null});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1200)
    pg.emulate_media(media='print')
    pg.wait_for_timeout(300)
    print(pg.evaluate(JS))
    srv.shutdown()
    ctx.close()
    br.close()
