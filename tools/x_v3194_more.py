#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.194 — 더보기 메뉴 줄 수·묶음 수 실측 + 기능 찾기 항목 수 + 설명서 '4묶음 · N줄' 확인."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    pg.click('#tabMore')
    pg.wait_for_timeout(600)
    d = json.loads(pg.evaluate(r"""() => {
      const m = document.getElementById('moreMenu');
      if (!m) return JSON.stringify({none: true});
      const rows = [...m.querySelectorAll('a, button, .more-item, [role=button]')].map(e => e.innerText.replace(/\s+/g, ' ').trim().slice(0, 50)).filter(Boolean);
      const groups = [...m.querySelectorAll('.more-group-title, .more-head, h4, .more-cat')].map(e => e.innerText.replace(/\s+/g, ' ').trim());
      return JSON.stringify({text: m.innerText.slice(0, 1500), rows, nrows: rows.length, groups,
        html_cls: [...new Set([...m.querySelectorAll('*')].map(e => (e.className || '').toString().split(' ')[0]).filter(Boolean))]});
    }"""))
    print(json.dumps(d, ensure_ascii=False, indent=1)[:3000])
    ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    d2 = json.loads(pg.evaluate(r"""() => {
      const v = document.getElementById('manual');
      const t = v.innerHTML;
      const i = t.indexOf('4묶음');
      return JSON.stringify({i, ctx: i >= 0 ? t.slice(i - 300, i + 120).replace(/<[^>]+>/g, '|') : ''});
    }"""))
    print(json.dumps(d2, ensure_ascii=False)[:1000])
    ctx.close()
    br.close()
    srv.shutdown()
