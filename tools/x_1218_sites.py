#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.180 — 관측 명소 34곳 siteUrl 실제 응답 확인."""
import functools, http.server, json, pathlib, socketserver, subprocess, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


srv = S(('127.0.0.1', 0), functools.partial(Q, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
port = srv.server_address[1]

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page()
    pg.goto(f'http://127.0.0.1:{port}/mobile.html#sites', wait_until='load')
    pg.wait_for_timeout(2500)
    sites = json.loads(pg.evaluate("() => JSON.stringify(((window.SKY_DATA && SKY_DATA.sites) || (window.D && D.sites) || []).map(s => [s.name, s.siteUrl]))"))
    br.close()
srv.shutdown()
print('사이트', len(sites))

rows = []
for (nm, u) in sites:
    code = 'ERR'
    try:
        out = subprocess.run(['curl', '-sL', '-o', '/dev/null', '-w', '%{http_code}', '--max-time', '14',
                              '-A', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15',
                              u], capture_output=True, text=True, timeout=20)
        code = (out.stdout or '').strip() or 'ERR'
    except Exception as e:
        code = 'ERR'
    rows.append((nm, u, code))
    print(code, nm, u[:110])

ok = [r for r in rows if r[2] == '200']
print('\n정상 200:', len(ok), '/', len(rows))
json.dump(rows, open('/workspace/tools-out/sites_1217.json', 'w'), ensure_ascii=False, indent=1)
