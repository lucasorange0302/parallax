#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""첫 화면 준비 시간 — 4G·CPU 4배 느리게에서 첫 그림·is-ready·load."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page()
    cdp = ctx.new_cdp_session(pg)
    cdp.send('Network.enable')
    cdp.send('Network.emulateNetworkConditions', {'offline': False, 'latency': 150,
                                                  'downloadThroughput': int(1.6e6 / 8), 'uploadThroughput': int(750e3 / 8)})
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    total = {'bytes': 0, 'n': 0}
    pg.on('response', lambda r: None)
    pg.goto(BASE + '/mobile.html#today', wait_until='load')
    m = json.loads(pg.evaluate("""() => {
      const nav = performance.getEntriesByType('navigation')[0] || {};
      const paint = {};
      performance.getEntriesByType('paint').forEach(p => paint[p.name] = Math.round(p.startTime));
      const res = performance.getEntriesByType('resource');
      let bytes = 0; res.forEach(r => bytes += r.transferSize || 0);
      return JSON.stringify({domContentLoaded: Math.round(nav.domContentLoadedEventEnd || 0),
        load: Math.round(nav.loadEventEnd || 0), paint, nres: res.length, transferKB: Math.round(bytes/1024),
        ready: document.body.classList.contains('is-ready'),
        boot: !!document.getElementById('bootNote')});
    }"""))
    print('after load:', json.dumps(m, ensure_ascii=False))
    try:
        pg.wait_for_function("document.body.classList.contains('is-ready')", timeout=30000)
        print('is-ready at', pg.evaluate("Math.round(performance.now())"), 'ms')
    except Exception as e:
        print('is-ready timeout')
    print('after ready:', pg.evaluate("""() => {
      const res = performance.getEntriesByType('resource');
      let bytes = 0; res.forEach(r => bytes += r.transferSize || 0);
      const big = res.map(r => [r.name.split('/').pop(), Math.round((r.transferSize||0)/1024)]).sort((a,b)=>b[1]-a[1]).slice(0,8);
      return JSON.stringify({now: Math.round(performance.now()), transferKB: Math.round(bytes/1024), n: res.length, big});
    }"""))
    ctx.close()
    br.close()
