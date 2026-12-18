import asyncio, json
from playwright.async_api import async_playwright

URL = 'http://127.0.0.1:8811/mobile.html'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                                  service_workers='block', device_scale_factor=2)
        await ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.live.conArt','1')}catch(e){}")
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        pg.on('console', lambda m: errs.append('CONSOLE ' + m.text) if m.type == 'error' else None)
        await pg.goto(URL, wait_until='networkidle')
        await pg.wait_for_timeout(1200)
        print('ver', await pg.evaluate("document.querySelector('#appVer').textContent"))
        print('qna', await pg.evaluate("LearnQnA && LearnQnA.count"))
        # catalog
        await pg.evaluate("location.hash='#catalog'")
        await pg.wait_for_timeout(600)
        tabs = await pg.evaluate("[...document.querySelectorAll('.cat-tab')].map(x=>{const r=x.getBoundingClientRect();return [Math.round(r.x),Math.round(r.y),Math.round(r.width)]})")
        print('tabs', tabs)
        # C2 open + search
        await pg.evaluate("document.querySelector('#cat2') && document.querySelector('#cat2').scrollIntoView()")
        await pg.fill('#c2q', 'HIP 91262')
        await pg.wait_for_timeout(900)
        print('c2 count', await pg.evaluate("document.querySelector('#c2count').textContent"))
        print('c2 names', await pg.evaluate("[...document.querySelectorAll('#c2grid .c2-name')].map(x=>x.textContent).slice(0,6)"))
        await pg.fill('#c2q', '별 Vega')
        await pg.wait_for_timeout(700)
        print('별Vega names', await pg.evaluate("[...document.querySelectorAll('#c2grid .c2-name')].map(x=>x.textContent).slice(0,6)"))
        await pg.fill('#c2q', 'HD 172167')
        await pg.wait_for_timeout(700)
        print('HD names', await pg.evaluate("[...document.querySelectorAll('#c2grid .c2-name')].map(x=>x.textContent).slice(0,4)"))
        # open card & modal
        await pg.evaluate("document.querySelector('#c2grid .c2-card') && document.querySelector('#c2grid .c2-card').click()")
        await pg.wait_for_timeout(1200)
        print('modal', await pg.evaluate("document.querySelector('#spaceModal') && !document.querySelector('#spaceModal').hidden"))
        print('facts', await pg.evaluate("[...document.querySelectorAll('#smFacts dt')].map(x=>x.textContent)"))
        print('alias', await pg.evaluate("document.querySelector('#smAlias') && document.querySelector('#smAlias').textContent.slice(0,120)"))
        print('photo', await pg.evaluate("document.querySelector('#smPhoto img') && document.querySelector('#smPhoto img').src.slice(0,110)"))
        await pg.evaluate("document.querySelector('#spaceModal .sm-close').click()")
        # star from index
        await pg.fill('#c2q', 'HIP 95497')
        await pg.wait_for_timeout(700)
        print('RR names', await pg.evaluate("[...document.querySelectorAll('#c2grid .c2-name')].map(x=>x.textContent).slice(0,4)"))
        # learn QnA/history/lab
        await pg.evaluate("location.hash='#learn'")
        await pg.wait_for_timeout(600)
        await pg.evaluate("document.querySelector('[data-learn-tab=\\\"qna\\\"]') && document.querySelector('[data-learn-tab=\\\"qna\\\"]').click()")
        await pg.wait_for_timeout(800)
        print('qna cards', await pg.evaluate("document.querySelectorAll('#learnQnaBody .qna-card').length"))
        await pg.evaluate("document.querySelector('[data-learn-tab=\\\"history\\\"]') && document.querySelector('[data-learn-tab=\\\"history\\\"]').click()")
        await pg.wait_for_timeout(600)
        print('history era items', await pg.evaluate("document.querySelectorAll('#historyTimeline .tl-item').length"))
        await pg.evaluate("document.querySelector('[data-hview=\\\"who\\\"]') && document.querySelector('[data-hview=\\\"who\\\"]').click()")
        await pg.wait_for_timeout(500)
        print('history who items', await pg.evaluate("document.querySelectorAll('#historyTimeline .who-item').length"))
        print('first who', await pg.evaluate("document.querySelector('#historyTimeline .who-item h4') && document.querySelector('#historyTimeline .who-item h4').textContent"))
        await pg.evaluate("document.querySelector('[data-hview=\\\"era\\\"]') && document.querySelector('[data-hview=\\\"era\\\"]').click()")
        await pg.evaluate("document.querySelector('[data-learn-tab=\\\"lab\\\"]') && document.querySelector('[data-learn-tab=\\\"lab\\\"]').click()")
        await pg.wait_for_timeout(700)
        print('lab sims', await pg.evaluate("document.querySelectorAll('#learnLabBody .lsim').length"))
        # play mass
        await pg.evaluate("document.querySelector('[data-lsim=\\\"mass\\\"] [data-act=\\\"play\\\"]').click()")
        await pg.wait_for_timeout(300)
        print('mass pause label', await pg.evaluate("document.querySelector('[data-lsim=\\\"mass\\\"] [data-act=\\\"play\\\"]').textContent"))
        await pg.evaluate("document.querySelector('[data-lsim=\\\"kepler\\\"] input[type=range]').value='0.8'; document.querySelector('[data-lsim=\\\"kepler\\\"] input[type=range]').dispatchEvent(new Event('input'))")
        await pg.wait_for_timeout(300)
        print('kepler overflow', await pg.evaluate("""(()=>{const cv=document.querySelector('[data-lsim=\\\"kepler\\\"] canvas');return {w:cv.width,h:cv.height,sw:cv.parentNode.clientWidth}})()"""))
        # redshift play changes
        await pg.evaluate("document.querySelector('[data-lsim=\\\"redshift\\\"] [data-act=\\\"play\\\"]').click()")
        await pg.wait_for_timeout(1500)
        print('redshift readout', await pg.evaluate("document.querySelector('[data-lsim=\\\"redshift\\\"] .sim-readout').textContent.slice(0,80)"))
        await pg.screenshot(path='/workspace/tmp/lab.png')
        print('errors', errs[:8])
        await b.close()

asyncio.run(main())
