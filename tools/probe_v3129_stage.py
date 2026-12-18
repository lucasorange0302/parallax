#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.129 탐색용 — 데스크톱 라이브 무대 높이 실험"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3129-probe')
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--force-device-scale-factor=1'])
    for (w, h, tag) in [(1280, 800, 'd1280'), (1024, 768, 't1024'), (1440, 900, 'd1440')]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(w, h), mobile=False)
        pg.wait_for_timeout(2500)
        pg.evaluate("""() => {
          ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.parentNode.removeChild(e); });
          const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none';
        }""")
        before = pg.evaluate("() => { const r = document.getElementById('liveStage').getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; }")
        pg.add_style_tag(content='html[data-layout="desktop"] .live-stage{aspect-ratio:auto !important;align-self:stretch;max-height:none !important;min-height:420px;}')
        pg.wait_for_timeout(1200)
        after = pg.evaluate("() => { const r = document.getElementById('liveStage').getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; }")
        ov = pg.evaluate("() => { const d = document.documentElement; return d.scrollWidth - d.clientWidth; }")
        print(tag, 'stage before', before, 'after', after, 'overflowX', ov, 'errs', errs[:2])
        pg.screenshot(path=str(OUT / ('%s-stage-stretch.png' % tag)))
        ctx.close()
    br.close()
srv.shutdown()
print('done')
