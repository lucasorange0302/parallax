#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    d = json.loads(pg.evaluate(r"""() => {
      const cs = getComputedStyle(document.documentElement);
      const b = getComputedStyle(document.body);
      const sheet = [...document.styleSheets].map(s => { try { return [...s.cssRules].length; } catch(e) { return -1; } });
      const has = (prop) => { for (const s of document.styleSheets) { try { for (const r of s.cssRules) { if (r.cssText && r.cssText.includes(prop)) return true; } } catch(e){} } return false; };
      const nums = [...document.querySelectorAll('#today *')].filter(e => e.children.length === 0 && /^[\d.,−\-+%°:]+$/.test((e.innerText||'').trim()) && e.innerText.trim().length > 0);
      const fv = {};
      nums.forEach(e => { const k = getComputedStyle(e).fontVariantNumeric; fv[k] = (fv[k]||0) + 1; });
      return JSON.stringify({
        htmlBg: cs.backgroundColor, bodyBg: b.backgroundColor, colorScheme: cs.colorScheme, bodyColorScheme: b.colorScheme,
        scrollBehavior: cs.scrollBehavior, tapHighlight: getComputedStyle(document.querySelector('.chip') || document.body).webkitTapHighlightColor,
        hasTapHighlightRule: has('tap-highlight'), hasScrollBehavior: has('scroll-behavior'), hasReducedMotion: has('prefers-reduced-motion'),
        hasTabular: has('tabular-nums'), hasColorScheme: has('color-scheme'), hasTextSizeAdjust: has('text-size-adjust'),
        nums: nums.length, fv,
        htmlAttrs: [...document.documentElement.attributes].map(a => a.name + '=' + a.value).join(' ')
      });
    }"""))
    print(json.dumps(d, ensure_ascii=False, indent=1))
    # scroll reset test
    pg.evaluate("() => { window.scrollTo(0, 2500); }"); pg.wait_for_timeout(400)
    y0 = pg.evaluate("() => Math.round(window.scrollY)")
    pg.evaluate("() => { location.hash = '#calendar'; }"); pg.wait_for_timeout(700)
    y1 = pg.evaluate("() => Math.round(window.scrollY)")
    pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(700)
    y2 = pg.evaluate("() => Math.round(window.scrollY)")
    print('scrollY before/after hash change:', y0, y1, y2)
    # 600ms: animation
    ctx.close(); br.close(); srv.shutdown()
