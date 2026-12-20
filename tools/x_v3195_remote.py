#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3195_remote'); OUT.mkdir(parents=True, exist_ok=True)
WX_FIX = open('/workspace/astronomy-site/tools/test_v3195.py', encoding='utf-8').read()
WX_FIX = WX_FIX[WX_FIX.index('WX_FIX = """'):]
WX_FIX = WX_FIX[len('WX_FIX = """'):WX_FIX.index('"""', 20)].rsplit('"""', 1)[0] if False else WX_FIX.split('"""')[1]

BASES = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]


def run():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])

        def open_at(base, hash_, w=390, h=844, mob=True):
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', hash_,
                                        viewport=(w, h), mobile=mob, init_extra=WX_FIX)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(2400)
            return ctx, pg, errs

        def shot_el(pg, sel, name):
            try:
                el = pg.query_selector(sel)
                if el:
                    el.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
                    el.screenshot(path=str(OUT / name)); return
            except Exception as e:
                print('err', name, str(e)[:60])
            print('missing', name)

        for tag, base in BASES:
            # 390 today full view + parts
            ctx, pg, errs = open_at(base, '#today')
            pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
            shot_el(pg, '#sunFacts', '%s_sunfacts_390.png' % tag)
            shot_el(pg, '#planetTable', '%s_planets_390.png' % tag)
            shot_el(pg, '#cloudChart', '%s_scores_390.png' % tag)
            ctx.close()
            # manual lead
            ctx, pg, errs = open_at(base, '#manual')
            shot_el(pg, '#manual .mn-row-lead', '%s_manual_lead_390.png' % tag)
            ctx.close()
            # records head + guide
            ctx, pg, errs = open_at(base, '#records')
            shot_el(pg, '#records .rec-guide', '%s_records_guide_390.png' % tag)
            ctx.close()
            # skymap dock
            ctx, pg, errs = open_at(base, '#skymap')
            vis = pg.evaluate_handle("[...document.querySelectorAll('#skymap .tm-quick')].filter(e => e.offsetParent !== null)[0]")
            try:
                el = vis.as_element(); el.scroll_into_view_if_needed(); pg.wait_for_timeout(200)
                el.screenshot(path=str(OUT / ('%s_dock_390.png' % tag)))
            except Exception as e:
                print('dock err', e)
            ctx.close()
            if tag == 'vercel':
                ctx, pg, errs = open_at(base, '#today', w=1280, h=800, mob=False)
                shot_el(pg, '#cloudChart', 'vercel_scores_1280.png')
                shot_el(pg, '#sunFacts', 'vercel_sunfacts_1280.png')
                ctx.close()
        br.close()
        print('done')


run()
