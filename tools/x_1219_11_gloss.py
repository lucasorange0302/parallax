#!/usr/bin/env python3
import json, pathlib, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#glossary',viewport=(390,844),mobile=True)
    pg.wait_for_timeout(1600)
    d=json.loads(pg.evaluate("() => JSON.stringify((window.D||window.OneulBam&&OneulBam.D||{}).glossary||[])") )
    if not d:
        d=json.loads(pg.evaluate("() => JSON.stringify(window.PARALLAX_DATA ? PARALLAX_DATA.glossary : [])"))
    print('n', len(d))
    if d:
        for g in d:
            dd=g.get('detail') or ''; ee=g.get('easy') or ''
            flags=[]
            if re.search(r'^#', dd, re.M): flags.append('##')
            if re.search(r'^>', dd, re.M): flags.append('>')
            if re.search(r'^---\s*$', dd, re.M): flags.append('---')
            if re.search(r'^- ', dd, re.M): flags.append('- ')
            if re.search(r'^\d+\. ', dd, re.M): flags.append('1.')
            if '**' in dd: flags.append('**')
            if '`' in dd or '`' in ee: flags.append('bt')
            if re.search(r'\[.+?\]\(.+?\)', dd): flags.append('link')
            if flags: print(flags, g.get('term'), '|', dd[:150].replace('\n','\\n'))
    srv.shutdown(); br.close()
