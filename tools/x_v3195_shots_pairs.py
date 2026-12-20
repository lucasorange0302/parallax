#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
SHOT = pathlib.Path('/workspace/screenshots/v3195'); SHOT.mkdir(parents=True, exist_ok=True)

WX_FIX = """try {
  const d = new Date(Date.now() + 9 * 3600000);
  const today = d.toISOString().slice(0, 10);
  const p = today.split('-').map(Number);
  const next = new Date(Date.UTC(p[0], p[1] - 1, p[2] + 1)).toISOString().slice(0, 10);
  const clouds = [39, 39, 17, 23, 37, 26, 37, 38, 66, 65, 59, 45, 47];
  const series = [];
  for (let a = 18; a <= 23; a++) series.push({ abs: a, hour: a, day: today, clock: a, cloud: clouds[a - 18], prob: 0, mm: 0 });
  for (let b = 0; b <= 6; b++) series.push({ abs: 24 + b, hour: b, day: next, clock: b, cloud: clouds[6 + b], prob: 0, mm: 0 });
  const snap = { status: 'ok', date: today, lat: 37.5665, lon: 126.978, series: series,
                 fetchedAt: Date.now() - 60000, tz: 'Asia/Seoul' };
  localStorage.setItem('skywx.37.57|126.98|' + today, JSON.stringify({ ts: Date.now(), snap: snap }));
} catch (e) {}"""


def run():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv = None
        if MODE == 'before':
            base = 'https://parallax-kr.vercel.app'; prefix = 'before'
        else:
            srv, base = T.local_server(); prefix = 'after'
        wait0 = 2600 if MODE == 'before' else 1600
        waitS = 900 if MODE == 'before' else 650

        def open_at(hash_, w=390, h=844, mob=True, wx=True):
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', hash_,
                                        viewport=(w, h), mobile=mob, init_extra=(WX_FIX if wx else None))
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(wait0)
            return ctx, pg, errs

        def shot_el(pg, sel, name):
            try:
                el = pg.query_selector(sel)
                if el:
                    el.scroll_into_view_if_needed()
                    pg.wait_for_timeout(250)
                    el.screenshot(path=str(SHOT / name))
                    return True
            except Exception as e:
                print('shot_err', name, str(e)[:80])
            print('missing', name, sel); return False

        # ---- 오늘 밤: 태양 고도·적위 / 행성 표 / 시각별 관측 지수
        ctx, pg, errs = open_at('#today')
        shot_el(pg, '#sunFacts', '%s_sunfacts_390.png' % prefix)
        shot_el(pg, '#planetTable', '%s_planets_390.png' % prefix)
        shot_el(pg, '#cloudChart', '%s_scores_390.png' % prefix)
        ctx.close()

        # ---- 스카이맵: 시간 도크(방향 칩)
        ctx, pg, errs = open_at('#skymap')
        vis = pg.evaluate_handle("[...document.querySelectorAll('#skymap .tm-quick')].filter(e => e.offsetParent !== null)[0]")
        try:
            el = vis.as_element()
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
            el.screenshot(path=str(SHOT / ('%s_dock_390.png' % prefix)))
        except Exception as e:
            print('dock err', e)
        ctx.close()

        # ---- 사용 설명서: 리드 줄
        ctx, pg, errs = open_at('#manual')
        shot_el(pg, '#manual .mn-row-lead', '%s_manual_lead_390.png' % prefix)
        ctx.close()

        # ---- 우주 기록관: 소개 + 안내 줄
        ctx, pg, errs = open_at('#records')
        shot_el(pg, '#records .section-head', '%s_records_head_390.png' % prefix)
        shot_el(pg, '#records .rec-guide', '%s_records_guide_390.png' % prefix)
        ctx.close()

        # ---- 관측 원리: 보름달 글 펼침
        ctx, pg, errs = open_at('#science')
        pg.evaluate("""() => { const ds=[...document.querySelectorAll('#science details.principle')];
          const d=ds.find(x=>/달빛|달이 밝으면|보름달/.test(x.innerText)); if(d){ d.open=true; d.scrollIntoView({block:'center'}); window.__d=d; } }""")
        pg.wait_for_timeout(500)
        el = pg.evaluate_handle("window.__d")
        try:
            el.as_element().screenshot(path=str(SHOT / ('%s_science_moon_390.png' % prefix)))
        except Exception as e:
            print('sci err', e)
        ctx.close()

        # ---- 초보자 가이드: 적위 계산기
        ctx, pg, errs = open_at('#guide')
        pg.evaluate("""() => { const i=document.getElementById('decCheck'); if(i){ i.value='-52.4'; i.dispatchEvent(new Event('input',{bubbles:true})); i.scrollIntoView({block:'center'}); } }""")
        pg.wait_for_timeout(400)
        try:
            sel = pg.evaluate("""() => { const r=document.getElementById('decResult'); if(!r) return null; const p=r.closest('.panel, .card, .decl-card, section, div'); return p ? (p.id ? '#'+p.id : null) : null; }""")
            el = pg.query_selector('#decResult')
            if el:
                par = el.evaluate_handle("e => e.parentElement")
                p_el = par.as_element()
                p_el.screenshot(path=str(SHOT / ('%s_guide_decl_390.png' % prefix)))
        except Exception as e:
            print('guide err', e)
        ctx.close()

        # ---- 20화면 전수 (390 · 1280)
        for w, h, mob in [(390, 844, True), (1280, 800, False)]:
            ctx, pg, errs = open_at('#today', w=w, h=h, mob=mob)
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(waitS)
                pg.screenshot(path=str(SHOT / ('%s_%s_%d.png' % (prefix, st, w))))
            ctx.close()
        br.close()
        if srv: srv.shutdown()
        print('done', prefix, base)


run()
