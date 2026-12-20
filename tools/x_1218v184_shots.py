#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.184 스크린샷 — 화면 전체(after)와 '누른 순간·가리킨 순간'의 확대 컷.

  사용: python3 tools/x_1218v184_shots.py <base|-> <outdir> <prefix>
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else '').rstrip('/')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/workspace/screenshots/v3184')
PRE = sys.argv[3] if len(sys.argv) > 3 else 'after'
OUT.mkdir(parents=True, exist_ok=True)

FULL_390 = ['today', 'catalog', 'calendar', 'sites', 'plan', 'board', 'learn', 'news', 'notices', 'records',
            'glossary', 'mysky', 'guide', 'science', 'spacearchive', 'lab', 'manual', 'mypage']
FULL_1280 = ['today', 'calendar', 'sites', 'board', 'learn', 'news', 'notices', 'records', 'glossary', 'lab']


class Force:
    def __init__(self, ctx, pg):
        self.pg, self.cdp = pg, ctx.new_cdp_session(pg)
        self.cdp.send('DOM.enable'); self.cdp.send('CSS.enable'); self.cdp.send('DOM.getDocument', {'depth': 0})

    def set(self, sel, pseudo):
        obj = self.cdp.send('Runtime.evaluate', {'expression': 'document.querySelector(%s)' % json.dumps(sel)})['result']
        if not obj.get('objectId'):
            return
        node = self.cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']
        try:
            self.cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': [pseudo] if pseudo else []})
        except Exception:
            self.cdp.send('DOM.getDocument', {'depth': 0})
            node = self.cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']
            self.cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': [pseudo] if pseudo else []})


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])

        # ---------------------------------------------- 폰(390) 전체 화면
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in FULL_390:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(1100 if st not in ('live', 'sites') else 1900)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(OUT / ('%s_m390_%s.png' % (PRE, st))))
        print('390 errs', errs[:2])
        ctx.close()

        # ---------------------------------------------- 데스크톱(1280) 전체 화면
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in FULL_1280:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(1100 if st not in ('sites',) else 1900)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(OUT / ('%s_d1280_%s.png' % (PRE, st))))
        print('1280 errs', errs[:2])
        ctx.close()

        # ---------------------------------------------- 폰 — 누른 순간(확대 컷)
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        F = Force(ctx, pg)
        CAP = [
            ('notices', '#ntList .nt-card.is-latest', 'press_notice_card'),
            ('notices', '#ntFilters .nt-chip', 'press_notice_chip'),
            ('glossary', '#glossary summary', 'press_glossary_row'),
            ('calendar', '#skcGrid .skc-day:not(.is-out)', 'press_calendar_cell'),
            ('records', '.rec-chip', 'press_rec_chip'),
            ('learn', '.learn-unit-head', 'press_learn_unit'),
        ]
        for view, sel, name in CAP:
            pg.evaluate("v => { location.hash = '#' + v; }", view)
            pg.wait_for_timeout(1100)
            el = pg.locator(sel).first
            el.scroll_into_view_if_needed()
            pg.wait_for_timeout(200)
            box = el.bounding_box()
            if not box:
                print('skip', name)
                continue
            pad = 10
            clip = {'x': max(0, box['x'] - pad), 'y': max(0, box['y'] - pad),
                    'width': min(390, box['width'] + pad * 2), 'height': box['height'] + pad * 2}
            pg.screenshot(path=str(OUT / ('%s_%s_off.png' % (PRE, name))), clip=clip)
            F.set(sel, 'active')
            pg.wait_for_timeout(120)
            pg.screenshot(path=str(OUT / ('%s_%s_on.png' % (PRE, name))), clip=clip)
            F.set(sel, '')
        print('press errs', errs[:2])
        ctx.close()

        # ---------------------------------------------- 데스크톱 — 가리킨 순간
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 900), mobile=False)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        F = Force(ctx, pg)
        for view, sel, name in [('sites', '.krl-item', 'hover_kr_item'),
                                ('notices', '#ntList .nt-card.is-latest', 'hover_latest_notice'),
                                ('glossary', '#glossary summary', 'hover_glossary_row')]:
            pg.evaluate("v => { location.hash = '#' + v; }", view)
            pg.wait_for_timeout(1200)
            el = pg.locator(sel).first
            el.scroll_into_view_if_needed()
            pg.wait_for_timeout(250)
            box = el.bounding_box()
            if not box:
                print('skip', name)
                continue
            clip = {'x': max(0, box['x'] - 8), 'y': max(0, box['y'] - 8),
                    'width': min(1280, box['width'] + 16), 'height': box['height'] + 16}
            pg.screenshot(path=str(OUT / ('%s_%s_off.png' % (PRE, name))), clip=clip)
            F.set(sel, 'hover')
            pg.wait_for_timeout(140)
            pg.screenshot(path=str(OUT / ('%s_%s_on.png' % (PRE, name))), clip=clip)
            F.set(sel, '')
        print('hover errs', errs[:2])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
