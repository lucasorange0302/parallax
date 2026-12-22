import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
SELS = ['.cc-val', '.cc-h', '.hour-moon', '.bn-now', '.site-tag', '.site-region-tag', '.event-type', '.event-date small',
        '.ws-badge', '.ms-pct', '.li-fact span', '.li-cap span', '.sim-ctrl-sub', '.deep-tag', '.lf-count', '.sat-src',
        '.sat-g-mag', '.brand-text small', '.night-seg', '.night-legend', '.badge', '.east-hanja', '.si-cell span', '.ac-line',
        '.cp-credit', '.score-tier', '.state-tag', '.live-chip', '.tm-chip', '.deep-tag', '.more-title']
JS = """(sels) => { const out = {}; for (const s of sels) {
  const els = [...document.querySelectorAll(s)].filter(e => e.getClientRects().length && !e.closest('[hidden]') && getComputedStyle(e).visibility!=='hidden');
  if (!els.length) continue;
  out[s] = [Math.min(...els.map(e=>Math.round(parseFloat(getComputedStyle(e).fontSize)*100)/100)), els.length];
} return JSON.stringify(out); }"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    agg = {}
    for st in ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('live','catalog','sites','spacearchive','news','learn') else 1000)
        r = json.loads(pg.evaluate(JS, SELS))
        for k, v in r.items():
            prev = agg.get(k)
            if prev is None or v[0] < prev[0]: agg[k] = v
        small = {k: v for k, v in r.items() if v[0] < 11.2}
        if small: print(st, small)
    print('ALL MIN', json.dumps({k: v for k, v in agg.items() if v[0] < 11.2}, ensure_ascii=False))
    ctx.close(); br.close()
