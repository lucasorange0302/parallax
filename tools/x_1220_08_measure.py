#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.208 before(live v3.207) / after(local v3.208) 실측 — 기능 찾기 ARIA · 탭 7종 키보드 · 학습관 펜 fade · 문구 자수."""
import json, pathlib, re, sys, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
if MODE == 'before':
    BASE = 'https://parallax-kr.vercel.app'
    srv = None
else:
    srv, BASE = T.local_server()

OUT = pathlib.Path('/workspace/tmp/v3208'); OUT.mkdir(parents=True, exist_ok=True)
res = {'mode': MODE, 'base': BASE}

def pagesrc():
    if MODE == 'before':
        return urllib.request.urlopen(BASE + '/index.html', timeout=20).read().decode('utf-8', 'ignore')
    return (pathlib.Path(__file__).resolve().parent.parent / 'index.html').read_text(encoding='utf-8')

src = pagesrc()
# 5 copy lines — <p class="section-sub"> … by key phrase
keys = ['머리 위 하늘 전체를', '관측 후기', '천문학 발견', '별 점상 노출, 망원경', '세 단계로 오늘 밤 하늘을']
copy = {}
tot = 0
for k in keys:
    m = re.search(r'<p class="section-sub">([^<]*(?:<b>[^<]*</b>[^<]*)*)</p>', src[src.index(k) - 200 if False else 0:]) if False else None
# simpler: find line containing key inside section-sub
for k in keys:
    idx = src.find(k)
    a = src.rfind('<p class="section-sub">', 0, idx)
    b = src.find('</p>', idx)
    inner = src[a + len('<p class="section-sub">'):b]
    txt = re.sub(r'<[^>]+>', '', inner)
    copy[k] = {'len': len(txt), 'text': txt}
    tot += len(txt)
res['copy'] = {'lines': copy, 'total': tot}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) sitefind ARIA
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ document.querySelector('#tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    res['sf0'] = pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList');
      return {role:i.getAttribute('role'), exp:i.getAttribute('aria-expanded'), ctrl:i.getAttribute('aria-controls'),
        auto:i.getAttribute('aria-autocomplete'), actd:i.getAttribute('aria-activedescendant'),
        listRole:l.getAttribute('role'), listLabel:l.getAttribute('aria-label')};}""")
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(320)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120)
    res['sf1'] = pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList'),it=l.querySelector('.mf-item');
      return {exp:i.getAttribute('aria-expanded'), actd:i.getAttribute('aria-activedescendant'), itemRole:it.getAttribute('role'),
        itemId:it.id, itemSel:it.getAttribute('aria-selected'), act:it.classList.contains('is-act'), n:l.querySelectorAll('.mf-item').length};}""")
    pg.fill('#siteFind', 'zzzz'); pg.wait_for_timeout(300)
    res['sf_none'] = pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList');
      return {exp:i.getAttribute('aria-expanded'), actd:i.getAttribute('aria-activedescendant'), hidden:l.hidden};}""")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(250)
    res['sf_esc'] = pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList');
      return {exp:i.getAttribute('aria-expanded'), actd:i.getAttribute('aria-activedescendant'), hidden:l.hidden, menuHidden:document.getElementById('moreMenu').hidden};}""")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)

    # 2) today tierTabs
    def tabseq(pg, key, sel, attr):
        return pg.evaluate("""([sel,attr])=>{const a=document.activeElement; return (a.getAttribute(attr)||a.innerText||'').trim().replace(/\\s+/g,' ').slice(0,10)+'|'+(a.getAttribute('aria-selected')||'')+'|'+a.tabIndex;}""", [sel, attr])

    res['tier'] = {'tabidx': pg.evaluate("()=>[...document.querySelectorAll('#tierTabs .tier-tab')].map(t=>t.tabIndex)")}
    pg.evaluate("()=>{const t=document.querySelector('#tierTabs .tier-tab'); if(t) t.focus();}")
    seq = []
    for k in ['ArrowRight', 'ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(160)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.innerText||'').trim()+'|'+(a.getAttribute('aria-selected')||'')+'|'+a.tabIndex+'|'+(OneulBam.state.equip);}")])
    res['tier']['keys'] = seq
    res['tier']['errs'] = errs[:2]
    ctx.close()

    # 3) catalog cat-tabs (Home/End)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    res['cat'] = {'tabidx': pg.evaluate("()=>[...document.querySelectorAll('.cat-tab')].map(t=>t.tabIndex)")}
    pg.evaluate("()=>document.getElementById('tabObjects').focus()")
    seq = []
    for k in ['ArrowRight', 'End', 'Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(140)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return a.id+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")])
    res['cat']['keys'] = seq
    ctx.close()

    # 4) learn tabs + levels + history + panel animation
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    res['ltabs'] = {'tabidx': pg.evaluate("()=>[...document.querySelectorAll('.learn-tab')].map(t=>t.tabIndex)")}
    pg.evaluate("()=>document.querySelector('.learn-tab').focus()")
    seq = []
    for k in ['ArrowRight', 'ArrowRight', 'ArrowRight', 'Home', 'End', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(220)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-learn-tab')||'')+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex+'|cur:'+!document.getElementById('learnCurriculum').hidden+'|his:'+!document.getElementById('learnHistory').hidden+'|lab:'+!document.getElementById('learnLab').hidden;}")])
    res['ltabs']['keys'] = seq
    # focus outline computed on learn-tab via keyboard
    res['ltabs']['outline'] = pg.evaluate("()=>{const a=document.activeElement; if(!a) return ''; const cs=getComputedStyle(a); return cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor;}")
    # panel animation after clicking qna tab
    pg.evaluate("()=>{const t=document.querySelector('.learn-tab[data-learn-tab=\"qna\"]'); if(t) t.click();}")
    pg.wait_for_timeout(80)
    res['learn_anim'] = pg.evaluate("()=>{const p=document.getElementById('learnQna'); if(!p || p.hidden) return null; const cs=getComputedStyle(p); return cs.animationName+'|'+cs.animationDuration;}")
    # levels
    pg.evaluate("()=>{const t=document.querySelector('.learn-tab[data-learn-tab=\"curriculum\"]'); if(t) t.click();}")
    pg.wait_for_timeout(250)
    res['levels'] = {'tabidx': pg.evaluate("()=>[...document.querySelectorAll('.learn-level')].map(t=>t.tabIndex)")}
    pg.evaluate("()=>{const t=document.querySelector('.learn-level'); if(t) t.focus();}")
    seq = []
    for k in ['ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(180)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.innerText||'').trim()+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")])
    res['levels']['keys'] = seq
    # history
    pg.evaluate("()=>{const t=document.querySelector('.learn-tab[data-learn-tab=\"history\"]'); if(t) t.click();}")
    pg.wait_for_timeout(450)
    res['hist'] = {'tabidx': pg.evaluate("()=>[...document.querySelectorAll('.history-views [data-hview]')].map(t=>t.tabIndex)")}
    pg.evaluate("()=>{const t=document.querySelector('[data-hview=\"era\"]'); if(t) t.focus();}")
    seq = []
    for k in ['ArrowRight', 'ArrowLeft', 'End', 'Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(180)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-hview')||'')+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")])
    res['hist']['keys'] = seq
    res['learn_errs'] = errs[:3]
    ctx.close()

    # 5) lab tabs
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1400)
    res['lab'] = {'tabidx': pg.evaluate("()=>[...document.querySelectorAll('.lab-tab')].map(t=>t.tabIndex)")}
    pg.evaluate("()=>document.querySelector('.lab-tab').focus()")
    seq = []
    for k in ['ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(160)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-tab')||'')+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex+'|panel:'+(document.querySelector('.lab-panel.is-active')||{}).id;}")])
    res['lab']['keys'] = seq
    res['lab']['outline'] = pg.evaluate("()=>{const a=document.activeElement; if(!a) return ''; const cs=getComputedStyle(a); return cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor;}")
    ctx.close()

    # 6) mypage tabs
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    res['mp'] = {'tabidx': pg.evaluate("()=>[...document.querySelectorAll('#mpTabs [data-mp-tab]')].map(t=>t.tabIndex)")}
    pg.evaluate("()=>document.querySelector('#mpTabs .is-active, #mpTabs [data-mp-tab]').focus()")
    seq = []
    for k in ['ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(180)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-mp-tab')||'')+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")])
    res['mp']['keys'] = seq
    ctx.close()

    # 7) reduced-motion after check (local only meaningful)
    if MODE != 'before':
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
        pg.emulate_media(reduced_motion='reduce')
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1400)
        pg.evaluate("()=>{const t=document.querySelector('.learn-tab[data-learn-tab=\"qna\"]'); if(t) t.click();}")
        pg.wait_for_timeout(80)
        res['learn_anim_reduced'] = pg.evaluate("()=>{const p=document.getElementById('learnQna'); if(!p || p.hidden) return null; const cs=getComputedStyle(p); return cs.animationName+'|'+cs.animationDuration;}")
        ctx.close()
    br.close()
if srv:
    srv.shutdown()
(OUT / ('measure_%s.json' % MODE)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(res, ensure_ascii=False, indent=1))
