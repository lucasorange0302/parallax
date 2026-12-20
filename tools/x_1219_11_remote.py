#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.200 실서버 스크린샷 — Vercel·GitHub Pages 의 v3.200 화면(항목 11장 × 두 주소)."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

HOSTS = {'vercel': 'https://parallax-kr.vercel.app', 'pages': 'https://lucasorange0302.github.io/parallax'}
tag = sys.argv[1]
base = HOSTS[tag]
SHOT = pathlib.Path('/workspace/screenshots/v3200_remote'); SHOT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    def open_at(hash_, w=390, h=844, mob=True):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', hash_, viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='*,*::before,*::after{animation:none!important;transition:none!important;}')
        pg.wait_for_timeout(2400)
        return ctx, pg, errs

    def snap(pg, sel, name):
        try:
            pg.evaluate("(s) => { document.querySelectorAll('.__shot_el').forEach(e=>e.classList.remove('__shot_el')); const el=[...document.querySelectorAll(s)].find(x=>x.getBoundingClientRect().width>0); if(el){ el.classList.add('__shot_el'); el.scrollIntoView({block:'center'}); } }", sel)
            pg.wait_for_timeout(400)
            el = pg.query_selector('.__shot_el')
            if not el: print('missing', name); return False
            try:
                el.screenshot(path=str(SHOT / ('%s_%s' % (tag, name))), timeout=5000); print('saved', name); return True
            except Exception:
                bb = json.loads(pg.evaluate("() => { const r=document.querySelector('.__shot_el').getBoundingClientRect(); return JSON.stringify({x:r.x,y:r.y,width:r.width,height:r.height}); }"))
                pg.screenshot(path=str(SHOT / ('%s_%s' % (tag, name))), clip={'x': max(0, bb['x']), 'y': max(0, bb['y']), 'width': max(1, min(bb['width'], 390)), 'height': max(1, min(bb['height'], 844))})
                print('saved(clip)', name); return True
        except Exception as e:
            print('shot_err', name, str(e)[:90]); return False

    for term, tagf, name in [('코로나', 'glossary_corona_390.png', '코로나'),
                             ('박명', 'glossary_twilight_390.png', '박명'),
                             ('분해능', 'glossary_resolution_390.png', '분해능'),
                             ('실시야', 'glossary_fov_390.png', '실시야')]:
        ctx, pg, errs = open_at('#glossary')
        try:
            pg.fill('#glossSearch', term); pg.wait_for_timeout(900)
            pg.evaluate("() => { document.querySelectorAll('#glossaryList .gloss-item').forEach(d=>d.open=true); }")
            pg.wait_for_timeout(400)
            snap(pg, '#glossaryList .gloss-item', tagf)
        except Exception as e: print('err', name, str(e)[:90])
        ctx.close()

    ctx, pg, errs = open_at('#catalog'); pg.wait_for_timeout(500)
    snap(pg, '#catalogGrid .obj-card', 'catalog_aim_390.png'); ctx.close()

    ctx, pg, errs = open_at('#records'); pg.wait_for_timeout(500)
    snap(pg, '#records .rec-guide', 'records_guide_390.png'); ctx.close()

    ctx, pg, errs = open_at('#manual'); pg.wait_for_timeout(400)
    pg.evaluate("() => { const e=[...document.querySelectorAll('#manual .op-txt')].find(x=>/도감·기록관/.test(x.innerText)); if(e) e.classList.add('__target'); }")
    snap(pg, '#manual .op-txt.__target', 'manual_aim_390.png'); ctx.close()

    ctx, pg, errs = open_at('#skymap'); pg.wait_for_timeout(600)
    snap(pg, '.tm-dock', 'skymap_dock_390.png'); ctx.close()

    ctx, pg, errs = open_at('#lab')
    snap(pg, '#lab .explain', 'lab_explain_390.png'); ctx.close()

    ctx, pg, errs = open_at('#today'); pg.wait_for_timeout(600)
    snap(pg, '#cloudChart .cc-scores', 'today_scores_390.png')
    snap(pg, '#today .hour-cell, #today .hour-obj', 'today_rec_390.png'); ctx.close()

    br.close()
print('done', tag)
