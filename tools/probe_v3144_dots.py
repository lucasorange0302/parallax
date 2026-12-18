import sys, pathlib, json, datetime as dt, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
exec(open('tools/probe_v3144_head.py').read().split('srv, base')[0].split('from playwright.sync_api import sync_playwright')[1])
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, mob in ((390, True), (768, False), (1280, False)):
        ctx = br.new_context(viewport={'width': w, 'height': 844}, is_mobile=mob, has_touch=mob, locale='ko-KR',
                             timezone_id='Asia/Seoul', user_agent=T.UA if mob else None, service_workers='block')
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page(); pg.route('https://api.open-meteo.com/**', mock)
        pg.goto(base + '/' + ('mobile.html' if mob else 'desktop.html') + '#sites', wait_until='load'); pg.wait_for_timeout(2800)
        pg.evaluate("() => { const f=document.getElementById('firstVisit'); if(f) f.hidden=true; }")
        out = pg.evaluate("""() => {
          const regs = [...document.querySelectorAll('#krMapRegions .kr-reg')].map(g => {
            const d = g.querySelector('.kr-dot'); const r = d.getBoundingClientRect();
            const nm = g.querySelector('.kr-name').getBoundingClientRect();
            return { id: g.getAttribute('data-kr'), cx: r.left + r.width/2, cy: r.top + r.height/2, d: r.width,
                     name: [[nm.left,nm.top,nm.right,nm.bottom]] };
          });
          const pairs = [];
          for (let i=0;i<regs.length;i++) for (let j=i+1;j<regs.length;j++) {
            const a=regs[i], b=regs[j];
            const dist = Math.hypot(a.cx-b.cx, a.cy-b.cy);
            const need = (a.d + b.d)/2;
            if (dist < need * 1.35) pairs.push([a.id, b.id, Math.round(dist), Math.round(need)]);
          }
          /* 이름표가 다른 점(dot)을 덮는가 */
          const labelHit = [];
          regs.forEach(a => regs.forEach(b => {
            if (a===b) return;
            const [l,t,r,bo] = a.name[0];
            const dx = Math.max(l, Math.min(b.cx, r)), dy = Math.max(t, Math.min(b.cy, bo));
            const d2 = (dx-b.cx)**2 + (dy-b.cy)**2;
            if (d2 < (b.d/2)**2) labelHit.push([a.id + ' 이름표', b.id + ' 점']);
          }));
          return { dots: regs.map(r => [r.id, Math.round(r.d*10)/10]), pairs: pairs, labelHit: labelHit };
        }""")
        print(w, 'dot px', out['dots'][:3], 'pairs<1.35', out['pairs'], 'labelHit', out['labelHit'])
        ctx.close()
    br.close()
srv.shutdown()
