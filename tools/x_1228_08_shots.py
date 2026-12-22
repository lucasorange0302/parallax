#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.228 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1228_08_shots.py https://parallax-kr.vercel.app vercel
  python3 tools/x_1228_08_shots.py https://lucasorange0302.github.io/parallax pages
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3228')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'


def shot(pg, name):
    pg.screenshot(path=str(OUT / name))


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h in [(1024, 768), (768, 1024), (1280, 800)]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2600)
        shot(pg, '%s_live_%dx%d.png' % (TAG, w, h))
        ctx.close()
    # 390 더보기 — v3.228 표기
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.getElementById('tabMore'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    shot(pg, '%s_more_390.png' % TAG)
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
