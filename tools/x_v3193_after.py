#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — 수정 뒤 로컬 실측 확인(피드백 화면 라벨 · 가이드 · 체크리스트 · 마이페이지 · 조작 사전)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    print('== 피드백 「참고할 상황」 자동 채움 (20화면)')
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(650)
        v = pg.evaluate("""() => { const c = document.getElementById('fbContext'); if (c) c.value = '';
            try { window.Feedback && window.Feedback.open(); } catch (e) { return 'ERR ' + e; }
            const t = c ? c.value : '(none)'; try { window.Feedback.close(true); } catch (e) {}
            return t; }""")
        print('  %-12s %r' % (st, v))
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    print('== guide:', json.dumps(pg.evaluate("""() => { const v = document.getElementById('guide');
        const t = v.innerText.replace(/\\s+/g, ' ');
        return { dash: (t.match(/대시보드/g) || []).length, links: [...v.querySelectorAll('p a')].map(a => a.innerText + '>' + a.getAttribute('href')),
                 s1: v.querySelector('.step p').innerText.slice(0, 80), over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) }; }"""), ensure_ascii=False))
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    print('== plan:', pg.evaluate("() => { const t = document.getElementById('plan').innerText; const m = t.match(/일몰·천문박명[^\\n]*/); return m ? m[0] : 'none'; }"))
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    print('== mypage:', json.dumps(pg.evaluate("""() => { const s = [...document.querySelectorAll('#mpActivity small, #mypage small')].find(e => /관측지|오늘 밤/.test(e.innerText) && e.innerText.length < 60);
        return s ? {t: s.innerText, w: Math.round(s.getBoundingClientRect().width), sw: s.scrollWidth, cw: s.clientWidth} : null; }"""), ensure_ascii=False))
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    print('== manual:', json.dumps(pg.evaluate("""() => { const s = document.querySelector('#manual .mn-h small');
        const heads = [...document.querySelectorAll('#manual .op-cat-head')].map(e => e.innerText.replace(/\\s+/g, ' ').trim());
        return { sub: s ? s.innerText : '', subW: s ? Math.round(s.getBoundingClientRect().width) : 0, subH: s ? Math.round(s.getBoundingClientRect().height) : 0,
          subSW: s ? s.scrollWidth : 0, heads }; }"""), ensure_ascii=False))
    print('   console errors:', errs[:3])
    ctx.close()
    br.close(); srv.shutdown()
