#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.199 상세·모달 탐색 — 도감 상세 · 공지 상세 · 자료관 상세 · 기록관 펼침 · 사이트 카드."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    # find clickable catalog cards
    info = pg.evaluate("""() => {
      const cands = [...document.querySelectorAll('#catalog [role=button], #catalog button, #catalog article, #catalog .cat-item, #catalog .cc-item')]
        .filter(e => e.offsetParent && e.getBoundingClientRect().width > 200).slice(0, 8)
        .map(e => ({tag: e.tagName, cls: (e.className||'').toString().slice(0,50), t: (e.innerText||'').replace(/\\s+/g,' ').slice(0,50)}));
      const first = document.querySelector('#catalogList > *, #catGrid > *, #catalog .cat-grid > *');
      return JSON.stringify({cands, first: first ? first.outerHTML.slice(0, 500) : null});
    }""")
    print('INFO', info[:1400])
    # try clicking a card containing '오리온 대성운' via search
    try:
        pg.fill('#catSearch', '오리온 대성운')
        pg.wait_for_timeout(700)
    except Exception as e:
        print('search err', str(e)[:100])
        # find search input
        ins = pg.evaluate("""() => [...document.querySelectorAll('#catalog input')].map(i => ({id:i.id, ph:i.placeholder, cls:i.className}))""")
        print('inputs', ins)
        if ins:
            pg.fill('#' + ins[0]['id'], '오리온 대성운') if ins[0].get('id') else pg.fill('#catalog input', '오리온 대성운')
            pg.wait_for_timeout(700)
    ids = pg.evaluate("""() => [...document.querySelectorAll('#catalog [data-obj], #catalog [data-id], #catalog [data-cc]')].slice(0,5).map(e => ({tag:e.tagName, cls:(e.className||'').toString().slice(0,40), a: [...e.attributes].map(a=>a.name+'='+a.value.slice(0,20)).join(' ').slice(0,160), t:(e.innerText||'').replace(/\\s+/g,' ').slice(0,40)}))""")
    print('CARDS', json.dumps(ids, ensure_ascii=False)[:1000])
    # click first card
    first = pg.query_selector('#catalog [data-obj], #catalog .cc-card, #catalog [data-cc-id], #catalog [data-open], #catalog li, #catalog article')
    if first:
        try:
            first.click()
            pg.wait_for_timeout(1200)
            m = pg.evaluate("""() => { const ms=[...document.querySelectorAll('.modal:not([hidden]), dialog[open], .sheet:not([hidden]), .drawer:not([hidden]), [role=dialog]:not([hidden])')].filter(e => e.offsetParent);
              return JSON.stringify(ms.map(e => ({cls:(e.className||'').toString, txt:e.innerText.slice(0,800)}))); }""")
            print('MODAL', m[:1800])
            pg.screenshot(path='/workspace/screenshots/v3199/probe_modal.png')
            pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
        except Exception as e:
            print('click err', str(e)[:150])
    ctx.close()
    # notice detail
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    try:
        pg.click('#notices .nt-item, #notices article, #notices button')
        pg.wait_for_timeout(800)
        m = pg.evaluate("""() => { const ms=[...document.querySelectorAll('.modal:not([hidden]), dialog[open], .sheet:not([hidden]), [role=dialog]:not([hidden])')].filter(e => e.offsetParent);
          return JSON.stringify(ms.map(e => ({cls:(e.className||'').toString, txt:e.innerText.slice(0,600)}))); }""")
        print('NOTICE MODAL', m[:1200])
        pg.keyboard.press('Escape')
    except Exception as e:
        print('notice err', str(e)[:120])
    ctx.close()
    # space archive detail
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#spacearchive', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    try:
        pg.click('#spacearchive .sa-card, #spacearchive article, #spacearchive button')
        pg.wait_for_timeout(800)
        m = pg.evaluate("""() => { const ms=[...document.querySelectorAll('.modal:not([hidden]), dialog[open], .sheet:not([hidden]), [role=dialog]:not([hidden])')].filter(e => e.offsetParent);
          return JSON.stringify(ms.map(e => ({cls:(e.className||'').toString, txt:e.innerText.slice(0,700)}))); }""")
        print('ARCHIVE MODAL', m[:1400])
        pg.screenshot(path='/workspace/screenshots/v3199/probe_archive_modal.png')
    except Exception as e:
        print('archive err', str(e)[:120])
    ctx.close()
    # records expanded — dump all expanded texts
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("""() => { document.querySelectorAll('#records .rec-head').forEach(h => h.click()); }""")
    pg.wait_for_timeout(900)
    txt = pg.evaluate("() => document.querySelector('#records').innerText")
    pathlib.Path('/workspace/tmp/v3199/records_open_390.txt').write_text(txt, encoding='utf-8')
    print('records open chars', len(txt))
    pg.screenshot(path='/workspace/screenshots/v3199/probe_records_open.png')
    ctx.close()
    if srv: srv.shutdown()
    br.close()
