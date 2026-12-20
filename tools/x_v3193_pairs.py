#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — before/after 대표 클로즈업. 인자: 접두사 base"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

PREFIX = sys.argv[1] if len(sys.argv) > 1 else 'before'
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3193')
OUT.mkdir(parents=True, exist_ok=True)


def shot(pg, name):
    pg.screenshot(path=str(OUT / ('%s_%s.png' % (PREFIX, name))))
    print('saved', PREFIX, name, flush=True)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv = None
    if BASE.startswith('/'):
        import functools, http.server, socketserver, threading
        hd = functools.partial(http.server.SimpleHTTPRequestHandler, directory=BASE)
        class S(socketserver.ThreadingTCPServer):
            allow_reuse_address = True; daemon_threads = True
        srv = S(('127.0.0.1', 0), hd)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = 'http://127.0.0.1:%d' % srv.server_address[1]
    elif BASE:
        base = BASE
    else:
        srv, base = T.local_server()

    # 1) 초보자 가이드 — 1·3단계 글
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => { const e = document.querySelector('#guide .step'); if (e) e.scrollIntoView({block: 'start'}); window.scrollBy(0, -90); }")
    pg.wait_for_timeout(400)
    shot(pg, 'guide_step1_390')
    pg.evaluate("() => { const e = document.querySelectorAll('#guide .step')[2]; if (e) e.scrollIntoView({block: 'center'}); }")
    pg.wait_for_timeout(400)
    shot(pg, 'guide_step3_390')
    ctx.close()

    # 2) 관측 체크리스트 — 일몰·천문박명 줄
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("""() => { const l = [...document.querySelectorAll('#plan label, #plan li')].find(e => /일몰·천문박명/.test(e.innerText));
        if (l) l.scrollIntoView({block: 'center'}); }""")
    pg.wait_for_timeout(400)
    shot(pg, 'plan_check_390')
    ctx.close()

    # 3) 마이페이지 — 관측지 칸
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("""() => { const s = [...document.querySelectorAll('#mpActivity *, #mypage *')].find(e => /바꿀 수 있습니다/.test(e.innerText) && e.innerText.length < 80);
        if (s) s.scrollIntoView({block: 'center'}); }""")
    pg.wait_for_timeout(400)
    shot(pg, 'mypage_obs_390')
    ctx.close()

    # 4) 피드백 창 — 「참고할 상황」 자동 채움 (마이페이지에서 열기)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => { try { window.Feedback.open(); } catch (e) {} }")
    pg.wait_for_timeout(600)
    shot(pg, 'feedback_mypage_390')
    pg.evaluate("() => { try { window.Feedback.close(true); } catch (e) {} }")
    pg.wait_for_timeout(300)
    pg.evaluate("() => { location.hash = '#lab'; }")
    pg.wait_for_timeout(800)
    pg.evaluate("() => { try { const c = document.getElementById('fbContext'); if (c) c.value = ''; window.Feedback.open(); } catch (e) {} }")
    pg.wait_for_timeout(500)
    shot(pg, 'feedback_lab_390')
    ctx.close()

    # 5) 사용 설명서 — 조작 사전 머리글
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("document.documentElement.style.scrollBehavior = 'auto';")
    pg.evaluate("""() => { const h = [...document.querySelectorAll('#manual .mn-h')][3];
        if (h) { const y = h.getBoundingClientRect().top + window.scrollY - 70; window.scrollTo(0, y); } }""")
    pg.wait_for_timeout(600)
    shot(pg, 'manual_op_head_390')
    pg.evaluate("""() => { const e = [...document.querySelectorAll('#manual .op-cat-head')][2];
        if (e) { const y = e.getBoundingClientRect().top + window.scrollY - 300; window.scrollTo(0, y); } }""")
    pg.wait_for_timeout(500)
    shot(pg, 'manual_op_cal_390')
    ctx.close()

    br.close()
    if srv:
        srv.shutdown()
print('pairs done', PREFIX)
