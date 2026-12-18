import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, service_workers='block')
        await ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1')}catch(e){}")
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://127.0.0.1:8811/mobile.html#live', wait_until='networkidle')
        await pg.wait_for_timeout(1500)
        print('view0', await pg.evaluate("location.hash"))
        # swipe tabbar right-to-left (next tab)
        await pg.evaluate("""(()=>{
          const bar=document.getElementById('tabBar'); const r=bar.getBoundingClientRect();
          const x0=r.left+r.width*0.8, y=r.top+r.height/2;
          function T(x){return new Touch({identifier:1,target:bar,clientX:x,clientY:y});}
          bar.dispatchEvent(new TouchEvent('touchstart',{touches:[T(x0)],changedTouches:[T(x0)],bubbles:true,cancelable:true}));
          bar.dispatchEvent(new TouchEvent('touchmove',{touches:[T(x0-90)],changedTouches:[T(x0-90)],bubbles:true,cancelable:true}));
          bar.dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[T(x0-90)],bubbles:true,cancelable:true}));
        })()""")
        await pg.wait_for_timeout(700)
        print('view after swipe left', await pg.evaluate("location.hash"))
        await pg.evaluate("""(()=>{
          const bar=document.getElementById('tabBar'); const r=bar.getBoundingClientRect();
          const x0=r.left+r.width*0.2, y=r.top+r.height/2;
          function T(x){return new Touch({identifier:1,target:bar,clientX:x,clientY:y});}
          bar.dispatchEvent(new TouchEvent('touchstart',{touches:[T(x0)],changedTouches:[T(x0)],bubbles:true,cancelable:true}));
          bar.dispatchEvent(new TouchEvent('touchmove',{touches:[T(x0+90)],changedTouches:[T(x0+90)],bubbles:true,cancelable:true}));
          bar.dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[T(x0+90)],bubbles:true,cancelable:true}));
        })()""")
        await pg.wait_for_timeout(700)
        print('view after swipe right', await pg.evaluate("location.hash"))
        # zenith manual drag
        await pg.evaluate("location.hash='#live'")
        await pg.wait_for_timeout(600)
        await pg.evaluate("(()=>{const L=OneulBam.live; L.sensor=false; L.az=180; L.alt=60; L.roll=0; L.mq=null; L.targetAz=180; L.targetAlt=60; OneulBam.kickLive&&OneulBam.kickLive();})()")
        await pg.wait_for_timeout(400)
        # drag upward many times
        box = await pg.evaluate("(()=>{const r=document.getElementById('liveCanvas').getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}})()")
        print('alt before', await pg.evaluate("OneulBam.live.alt"))
        for i in range(12):
            await pg.touchscreen.tap(195, 400)  # no-op tap to focus? (will open card maybe) -- skip
            break
        # use synthetic pointer events on stage
        await pg.evaluate("""(()=>{
          const st=document.getElementById('liveStage');
          const cx=195, cy=420;
          function pe(type,x,y){st.dispatchEvent(new PointerEvent(type,{pointerId:9,pointerType:'touch',clientX:x,clientY:y,bubbles:true,cancelable:true,button:0,isPrimary:true}));}
          pe('pointerdown',cx,cy);
          for(let i=1;i<=20;i++){ pe('pointermove',cx,cy-i*18); }
          pe('pointerup',cx,cy-360);
        })()""")
        await pg.wait_for_timeout(500)
        print('alt after drag up', await pg.evaluate("OneulBam && OneulBam.live && OneulBam.live.alt"), 'az', await pg.evaluate("OneulBam && OneulBam.live && OneulBam.live.az"))
        print('errors', errs[:5])
        await b.close()
asyncio.run(main())
