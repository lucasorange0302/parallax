#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.174 비교 스크린샷 — 쿠키가 안내 글자 위를 지날 때 · 라이브 하늘 박명 칩.

  Math.random 을 고정해 쿠키의 시작 자리·속도를 수정 전·후 같은 조건으로 만듭니다.
  python3 tools/x_1216_shots2.py https://parallax-kr.vercel.app before_v3174
  python3 tools/x_1216_shots2.py "" after_v3174
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'shots'
SHOT = pathlib.Path('/workspace/screenshots') / TAG
SHOT.mkdir(parents=True, exist_ok=True)

FIXRND = "Math.random = function(){ return 0.42; };"

COOKIE = r"""() => {
  const cf = document.getElementById('cookieFloat');
  if (!cf) return null;
  const r = cf.getBoundingClientRect(); const cs = getComputedStyle(cf);
  const btn = cf.querySelector('.cookie-float-btn');
  const br = btn ? btn.getBoundingClientRect() : null;
  return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
           op: Number(cs.opacity).toFixed(2), cls: cf.className,
           vis: br ? Math.round(br.width) : 0 };
}"""


def live_time(pg, hhmm):
    pg.evaluate("""(v) => {
      const card = document.getElementById('liveTimeCard');
      if (card && card.hidden) { const b = document.getElementById('liveTimeBtn'); if (b) b.click(); }
      const t = document.getElementById('ltcTime'); t.value = v;
      t.dispatchEvent(new Event('change', { bubbles: true }));
    }""", hhmm)
    pg.wait_for_timeout(1200)
    pg.evaluate("""() => { const b = document.getElementById('ltcClose'); if (b) b.click(); }""")
    pg.wait_for_timeout(500)


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            # ① 기록관 — 첫 방문 안내 글자 위를 쿠키가 지나는 순간(같은 자리로 맞춰 비교)
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True,
                                        init_extra=FIXRND)
            pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','0');}catch(e){}")
            pg.wait_for_timeout(3000)
            for i in range(6):
                pg.wait_for_timeout(1200)
                c = pg.evaluate(COOKIE)
                print('records t=%d cookie %s' % (i, c))
                pg.screenshot(path=str(SHOT / ('%s_records_%d.png' % (TAG, i))))
            ctx.close()

            # ② 폰 라이브 하늘 — 17:40(박명) · 12:00(낮)
            ctx2, pg2, e2 = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
            for hh in ('17:40', '12:00'):
                live_time(pg2, hh)
                pg2.screenshot(path=str(SHOT / ('%s_live_%s.png' % (TAG, hh.replace(':', '')))))
                print(hh, pg2.evaluate("() => { const c=document.getElementById('liveDayChip'); return c ? c.textContent + ' | ' + (c.hidden?'hidden':'shown') : 'none'; }"))
            ctx2.close()

            # ③ 컴퓨터 라이브 하늘 — 18:00 안내 문구
            ctx3 = br.new_context(viewport={'width': 1280, 'height': 800}, locale='ko-KR', timezone_id='Asia/Seoul')
            pg3 = ctx3.new_page()
            pg3.goto(base + '/desktop.html#live', wait_until='load')
            try:
                pg3.wait_for_load_state('networkidle', timeout=8000)
            except Exception:
                pass
            pg3.wait_for_timeout(2500)
            live_time(pg3, '18:00')
            pg3.screenshot(path=str(SHOT / ('%s_d1280_live_1800.png' % TAG)))
            print('desktop hint:', pg3.evaluate("() => { const h=document.getElementById('liveDayHint'); return h ? h.innerText : 'none'; }"))
            ctx3.close()
            print('errs', errs[:3], e2[:3])
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
