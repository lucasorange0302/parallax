"""용어사전 행의 「＋」 세로 위치 측정 — before(실서버 v3.180) / after(로컬 v3.181).

   두 줄 제목에서 ＋가 행의 가운데에 떠 있으면 표시가 두 줄 사이에 놓입니다.
   → 행을 잘라 ① 강조색(＋) 픽셀의 세로 중심 ② 첫 글자 줄의 세로 중심을 비교합니다.
"""
import json
import pathlib
import sys

from PIL import Image

sys.path.insert(0, str(pathlib.Path('tools').resolve()))
import test_v38 as T
from playwright.sync_api import sync_playwright

TARGET = sys.argv[1] if len(sys.argv) > 1 else 'local'
OUT = pathlib.Path('/workspace/screenshots/v3181')
if TARGET == 'live':
    base, srv, tag = 'https://parallax-kr.vercel.app', None, 'before'
else:
    srv, base = T.local_server()
    tag = 'after'


def marker_center(img):
    """강조 민트(＋) 픽셀의 (x중심, y중심)."""
    px = img.convert('RGB').load()
    w, h = img.size
    pts = [(x, y) for y in range(h) for x in range(min(w, 140))
           if (lambda c: c[1] > 140 and c[1] > c[0] + 40 and 100 < c[2] < 235)(px[x, y])]
    if not pts:
        return None, None
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def text_bands(img):
    """밝은 글자 줄(가로 밝기 합) 세로 띠 목록."""
    px = img.convert('RGB').load()
    w, h = img.size
    light = []
    for y in range(h):
        c = sum(1 for x in range(min(w, 400)) if sum(px[x, y]) > 330)
        light.append(c)
    bands, cur = [], None
    for i, c in enumerate(light):
        if c > 4:
            cur = cur or [i, i]
            cur[1] = i
        elif cur:
            bands.append(tuple(cur))
            cur = None
    if cur:
        bands.append(tuple(cur))
    return bands


with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', device_scale_factor=2,
                         service_workers='block')
    pg = ctx.new_page()
    pg.goto(base + '/mobile.html#glossary', wait_until='load')
    pg.wait_for_timeout(2500)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.evaluate("document.querySelectorAll('#glossaryList .gloss-item')[3].scrollIntoView({block:'center'})")
    pg.wait_for_timeout(700)
    info = json.loads(pg.evaluate("""() => {
      const items = [...document.querySelectorAll('#glossaryList .gloss-item')];
      const out = [];
      items.slice(0, 8).forEach((it, i) => {
        const s = it.querySelector('summary'); const r = s.getBoundingClientRect();
        const b = s.querySelector('b') || s; const rg = document.createRange(); rg.selectNodeContents(b);
        const lines = rg.getClientRects();
        out.push({i: i, top: r.top, h: r.height, left: r.left, w: r.width, n: lines.length,
                  firstTop: lines.length ? lines[0].top : null, firstH: lines.length ? lines[0].height : null,
                  text: (s.textContent || '').slice(0, 24)});
      });
      return JSON.stringify(out);
    }"""))
    two = [d for d in info if d['h'] > 50] or info[:2]
    print(json.dumps(two, ensure_ascii=False))
    for d in two[:2]:
        shot = OUT / ('%s_gloss_marker_%d.png' % (tag, d['i']))
        pg.screenshot(path=str(shot), clip={'x': d['left'], 'y': d['top'] - 2, 'width': d['w'], 'height': d['h'] + 4})
        img = Image.open(shot)
        mx, my = marker_center(img)
        bands = text_bands(img)
        scale = img.size[0] / max(1, d['w'])
        first = bands[0] if bands else None
        print('[%s] row%d 높이 %.1fpx · ＋ y중심 %s · 글자 띠 %s → 첫 줄 중심 %s' % (
            tag, d['i'], d['h'],
            None if my is None else round(my / scale, 1),
            [(round(a / scale, 1), round(b / scale, 1)) for a, b in bands[:3]],
            None if not first else round((first[0] + first[1]) / 2 / scale, 1)))
    ctx.close()
    br.close()
if srv:
    srv.shutdown()
