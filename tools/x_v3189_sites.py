#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fs=21에서 명소 지도 화면 — 무엇이 넘치고 무엇이 잘리는가."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app')

JS = r"""() => {
  const de = document.documentElement;
  const sec = document.getElementById('sites');
  const over = [];
  [...sec.querySelectorAll('*')].forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.width && r.right > de.clientWidth + 0.5 && r.height > 0)
      over.push({c: (e.className || '').slice(0, 30) + '|' + e.tagName, t: (e.innerText || '').trim().slice(0, 24),
                 right: Math.round(r.right), w: Math.round(r.width)});
  });
  const clip = [];
  [...sec.querySelectorAll('*')].forEach(e => {
    if (e.children.length) return;
    const t = (e.innerText || '').trim();
    if (t && e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0)
      clip.push({c: (e.className || '').slice(0, 30) + '|' + e.tagName, t: t.slice(0, 20),
                 sw: e.scrollWidth, cw: e.clientWidth, parent: (e.parentElement.className || '').slice(0, 30)});
  });
  return JSON.stringify({over: over.slice(0, 10), nover: over.length, clip: clip.slice(0, 4), nclip: clip.length});
}"""


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = (None, BASE)
        if BASE == 'local':
            srv, base = T.local_server()
        for w, h, mob in [(360, 800, True), (390, 844, True)]:
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(w, h), mobile=mob,
                                        init_extra="try{localStorage.setItem('ob.fs','21');}catch(e){}")
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            try:
                pg.wait_for_selector('#sites', timeout=15000)
            except Exception as e:
                print('nosection', e)
            pg.wait_for_timeout(2500)
            print(w, pg.evaluate(JS))
            pg.screenshot(path='/workspace/screenshots/v3189/fs21_sites_%d.png' % w)
            pg.evaluate("window.scrollTo(0, 1400)"); pg.wait_for_timeout(600)
            pg.screenshot(path='/workspace/screenshots/v3189/fs21_sites_%d_b.png' % w)
            ctx.close()
        br.close()
        if srv:
            srv.shutdown()


main()
