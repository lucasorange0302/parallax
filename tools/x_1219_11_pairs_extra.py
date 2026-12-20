import sys, pathlib, subprocess, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
WX_FIX = """try {
  const d = new Date(Date.now() + 9 * 3600000);
  const today = d.toISOString().slice(0, 10);
  const p = today.split('-').map(Number);
  const next = new Date(Date.UTC(p[0], p[1] - 1, p[2] + 1)).toISOString().slice(0, 10);
  const clouds = [39, 39, 17, 23, 37, 26, 37, 38, 66, 65, 59, 45, 47];
  const series = [];
  for (let a = 18; a <= 23; a++) series.push({ abs: a, hour: a, day: today, clock: a, cloud: clouds[a - 18], prob: 0, mm: 0 });
  for (let b = 0; b <= 6; b++) series.push({ abs: 24 + b, hour: b, day: next, clock: b, cloud: clouds[6 + b], prob: 0, mm: 0 });
  const snap = { status: 'ok', date: today, lat: 37.5665, lon: 126.978, series: series, fetchedAt: Date.now() - 60000, tz: 'Asia/Seoul' };
  localStorage.setItem('skywx.37.57|126.98|' + today, JSON.stringify({ ts: Date.now(), snap: snap }));
} catch (e) {}"""
from playwright.sync_api import sync_playwright
MODE=sys.argv[1]
SHOT=pathlib.Path('/workspace/screenshots/v3200')
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    proc=None; srv=None
    if MODE=='before':
        proc=subprocess.Popen(['python3','-m','http.server','8761'], cwd='/workspace/deploy/astronomy--pickle', stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.2); base='http://127.0.0.1:8761'; prefix='before'; w0=1800
    else:
        srv, base=T.local_server(); prefix='after'; w0=1600
    def op(h):
        ctx,pg,errs=T.open_page(br,base,'mobile.html',h,viewport=(390,844),mobile=True,init_extra=WX_FIX)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.add_style_tag(content='*,*::before,*::after{animation:none!important;transition:none!important;}')
        pg.wait_for_timeout(w0); return ctx,pg
    def snap(pg, sel, name):
        try:
            pg.evaluate("(s) => { document.querySelectorAll('.__shot_el').forEach(e=>e.classList.remove('__shot_el')); const el=[...document.querySelectorAll(s)].find(x=>x.getBoundingClientRect().width>0); if(el){ el.classList.add('__shot_el'); el.scrollIntoView({block:'center'}); } }", sel)
            pg.wait_for_timeout(500)
            el=pg.query_selector('.__shot_el')
            if not el: print('missing', sel); return
            try:
                el.screenshot(path=str(SHOT/name), timeout=4000); print('saved', name); return
            except Exception:
                pass
            box = pg.evaluate("() => { const r=document.querySelector('.__shot_el').getBoundingClientRect(); return JSON.stringify({x:r.x, y:r.y, width:r.width, height:r.height}); }")
            import json as _j
            bb = _j.loads(box)
            pg.screenshot(path=str(SHOT/name), clip={'x': max(0, bb['x']), 'y': max(0, bb['y']), 'width': min(bb['width'], 390), 'height': min(bb['height'], 844)})
            print('saved(clip)', name)
        except Exception as e: print('err', name, str(e)[:100])
    ctx,pg=op('#today')
    print('cc', pg.evaluate("document.querySelectorAll('.cc-sc').length"))
    snap(pg, '#cloudChart .cc-scores', '%s_today_scores_390.png' % prefix)
    ctx.close()
    ctx,pg=op('#skymap'); pg.wait_for_timeout(600)
    snap(pg, '.tm-dock', '%s_skymap_dock_390.png' % prefix)
    ctx.close()
    ctx,pg=op('#lab')
    snap(pg, '.explain', '%s_lab_explain_390.png' % prefix)
    ctx.close()
    if srv: srv.shutdown()
    if proc: proc.terminate()
    br.close()
