import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from probe_v3143_map import mock_weather
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.route('https://api.open-meteo.com/**', mock_weather)
    pg.goto(base+'/mobile.html#sites', wait_until='load'); pg.wait_for_timeout(2600)
    res = pg.evaluate("""() => { const svg=document.getElementById('krMap'); const out=[];
      svg.querySelectorAll('.kr-reg').forEach(g => {
        const num=g.querySelector('.kr-num').getBoundingClientRect(), nm=g.querySelector('.kr-name').getBoundingClientRect();
        out.push({k:g.getAttribute('data-kr'), num:[num.left,num.top,num.width,num.height].map(v=>Math.round(v)), name:[nm.left,nm.top,nm.width,nm.height].map(v=>Math.round(v)), txt:g.querySelector('.kr-name').textContent}); });
      return out; }""")
    def ov(a,b): return a[0]<b[0]+b[2] and a[0]+a[2]>b[0] and a[1]<b[1]+b[3] and a[1]+a[3]>b[1]
    boxes=[]
    for r in res:
        boxes.append((r['k']+' num', r['num'])); boxes.append((r['k']+' name', r['name']))
    bad=[]
    for i in range(len(boxes)):
        for j in range(i+1,len(boxes)):
            if boxes[i][0].split(' ')[0]==boxes[j][0].split(' ')[0]: continue
            if ov(boxes[i][1],boxes[j][1]): bad.append((boxes[i][0],boxes[j][0]))
    print('overlaps', len(bad), bad)
    el = pg.query_selector('#krMap'); el.screenshot(path='/workspace/screenshots/v3143probe/svg_region.png')
    br.close()
srv.shutdown()
