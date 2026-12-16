"""Optional smoke tests; requires Playwright and a selected installed browser. No dependency installation."""
import json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]

def run():
    entries=json.loads((ROOT/'Component-Index.json').read_text())
    passed=[]
    with sync_playwright() as p:
        engine=os.getenv('AAS_BROWSER','chromium')
        if engine not in ('chromium','firefox','webkit'): raise ValueError('Unsupported browser engine')
        browser=getattr(p,engine).launch(executable_path=os.getenv('CHROMIUM_PATH') or None if engine=='chromium' else None,args=['--no-sandbox'] if engine=='chromium' and os.getenv('CHROMIUM_NO_SANDBOX')=='1' else [])
        print('Engine:',engine,browser.version)
        for entry in entries:
            if 'preview' not in entry: continue
            page=browser.new_page(viewport={'width':320,'height':800},reduced_motion='reduce')
            page.route('http**', lambda route: route.abort())
            errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
            page.set_content((ROOT/entry["preview"]).read_text(encoding="utf-8")); page.locator('h1').wait_for()
            for width in (320,390,768,1440):
                page.set_viewport_size({'width':width,'height':800})
                assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), (entry['id'],width)
            id=entry['id']
            if id=='UI-BTN-01':
                page.keyboard.press('Tab'); assert page.locator('#action').evaluate('(e)=>e===document.activeElement'); page.keyboard.press('Enter'); assert 'Added' in page.locator('#result').inner_text(); assert page.locator('button[disabled]').is_disabled()
            elif id=='UI-CARD-01':
                page.get_by_role('link',name='Read details').click(); assert page.url.endswith('#details'); assert page.locator('#details').is_visible()
            elif id=='UI-LAYOUT-01':
                page.set_viewport_size({'width':320,'height':800}); assert len(page.locator('.grid').evaluate("e=>getComputedStyle(e).gridTemplateColumns.split(' ')"))==1
                page.set_viewport_size({'width':1440,'height':800}); assert len(page.locator('.grid').evaluate("e=>getComputedStyle(e).gridTemplateColumns.split(' ')"))>1; assert page.locator('.grid article:visible').count()==3
            elif id=='UI-FORM-01':
                page.locator('#email').fill('invalid'); page.locator('button').click(); assert not page.locator('#email').evaluate('(e)=>e.validity.valid'); assert page.locator('#result').inner_text()==''
                page.locator('#email').fill('example@example.com'); page.locator('button').click(); assert 'No message was sent' in page.locator('#result').inner_text()
            elif id=='UI-MODAL-01':
                page.locator('#open').click(); assert page.locator('dialog').evaluate('(e)=>e.open'); page.keyboard.press('Escape'); assert not page.locator('dialog').evaluate('(e)=>e.open'); assert page.locator('#open').evaluate('(e)=>e===document.activeElement')
            elif id=='UI-NAV-01':
                for width in (320,1440):
                    page.set_viewport_size({'width':width,'height':800})
                    page.get_by_role('link',name='Details').click()
                    page.wait_for_function("location.hash === '#details' && document.querySelector('[aria-current=location]')?.hash === '#details'")
                    page.get_by_role('link',name='Overview').click()
                    page.wait_for_function("location.hash === '#overview' && document.querySelector('[aria-current=location]')?.hash === '#overview'")
            elif id=='UI-LOAD-01':
                assert page.locator('.indicator').evaluate('(e)=>getComputedStyle(e).animationName')=='none'
            elif id=='UI-MOTION-01':
                assert page.locator('a').evaluate('(e)=>getComputedStyle(e).transitionDuration')=='0s'
            elif id=='UI-DISC-01':
                b=page.locator('#toggle'); b.click(); assert b.get_attribute('aria-expanded')=='true'; assert page.locator('#links').is_visible(); page.get_by_role('link',name='Details').focus(); page.keyboard.press('Escape'); assert not page.locator('#links').is_visible(); assert b.evaluate('(e)=>e===document.activeElement')
            elif id=='UI-FAQ-01':
                page.locator('summary').first.focus(); page.keyboard.press('Enter'); assert page.locator('details').first.evaluate('(e)=>e.open'); page.keyboard.press('Enter'); assert not page.locator('details').first.evaluate('(e)=>e.open')
            elif id=='UI-STEP-01':
                assert page.locator('#minus').is_disabled(); page.locator('#plus').click(); assert page.locator('#qty').input_value()=='2'; assert '£8' in page.locator('#total').inner_text(); page.locator('#qty').fill('10'); assert page.locator('#plus').is_disabled(); assert 'whole number' in page.locator('#total').inner_text(); page.locator('#qty').fill('9'); assert page.locator('#plus').is_disabled()
            elif id=='UI-ERR-01':
                page.locator('#ref').fill('bad'); page.locator('button').click(); assert page.locator('#ref').get_attribute('aria-invalid')=='true'; assert page.locator('#ref').input_value()=='bad'; page.locator('#ref').fill('A123'); page.locator('button').click(); assert 'No data sent' in page.locator('#result').inner_text(); assert page.locator('#ref').get_attribute('aria-invalid') is None
            elif id=='UI-FILTER-01':
                page.locator('#query').fill('Graph'); assert page.locator('#items li:visible').count()==1; page.locator('#query').fill('zzzz'); assert page.locator('#empty').is_visible(); page.locator('#clear').click(); assert page.locator('#items li:visible').count()==4
            elif id=='UI-TABLE-01':
                page.set_viewport_size({'width':320,'height':800}); assert page.locator('.scroll').evaluate('(e)=>e.scrollWidth>e.clientWidth'); assert page.locator('th[scope=row]').count()==2
            elif id=='UI-TABS-01':
                page.locator('#tab-a').focus(); page.keyboard.press('ArrowRight'); assert page.locator('#tab-b').evaluate('(e)=>e===document.activeElement'); assert page.locator('#tab-a').get_attribute('aria-selected')=='true'; page.keyboard.press('Enter'); assert page.locator('#panel-b').is_visible(); assert not page.locator('#panel-a').is_visible()
            elif id=='UI-PROGRESS-01':
                for _ in range(3): page.locator('#next').click()
                assert page.locator('#next').is_disabled(); assert page.locator('#progress').evaluate('(e)=>e.value')==3; page.locator('#reset').click(); assert page.locator('#progress').evaluate('(e)=>e.value')==0
            elif id=='UI-EMPTY-01':
                page.locator('#add').click(); assert not page.locator('#empty').is_visible(); page.get_by_role('button',name='Remove sample entry 1').click(); assert page.locator('#empty').is_visible()
            elif id=='UI-HERO-01':
                page.get_by_role('link',name='Read the example guide').click(); assert page.url.endswith('#guide')
            elif id=='UI-GAL-01':
                assert page.locator('figure figcaption').count()==3
            elif id=='UI-PRICE-01':
                assert 'not offers for sale' in page.locator('main').inner_text()
            elif id=='UI-CONTACT-01':
                assert 'No real contact details' in page.locator('main').inner_text()
            elif id=='UI-LAYOUT-02':
                page.get_by_role('link',name='Next steps').click(); assert page.url.endswith('#next')
            elif id=='UI-MOTION-02':
                page.locator('#press').click(); assert 'Local actions: 1' in page.locator('#feedback').inner_text(); assert page.locator('#press').evaluate('(e)=>getComputedStyle(e).transitionDuration')=='0s'
            elif id=='UI-BTN-04':
                page.set_viewport_size({'width':320,'height':800}); page.locator('#primary').focus(); page.keyboard.press('Enter'); assert page.locator('#result').inner_text()=='Local choice selected'; page.locator('#secondary').click(); assert page.locator('#result').inner_text()=='Local comparison selected'; assert page.locator('#secondary').evaluate("e=>getComputedStyle(e).justifyContent==='center'&&getComputedStyle(e).alignItems==='center'"); page.get_by_role('link',name='Read details').click(); assert page.url.endswith('#details')
            elif id=='UI-BTN-05':
                b=page.locator('#toggle'); b.click(); assert b.get_attribute('aria-pressed')=='true'; assert 'Saved in this local example' in page.locator('#result').inner_text(); b.click(); assert b.get_attribute('aria-pressed')=='false'; assert b.evaluate("e=>getComputedStyle(e).justifyContent==='center'")
            elif id=='UI-BTN-06':
                page.evaluate("Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:()=>Promise.reject(new Error('test denied'))}})"); page.locator('#copy').click(); page.wait_for_function("document.querySelector('#result').textContent.includes('manually')"); assert page.locator('#value').evaluate('e=>e===document.activeElement&&e.selectionEnd===e.value.length')
                page.evaluate("Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:v=>{window.copied=v;return Promise.resolve()}}})"); page.locator('#copy').click(); page.wait_for_function("document.querySelector('#result').textContent==='Copied reference'"); assert page.evaluate('window.copied')=='AAS-EXAMPLE'
            elif id=='UI-BRAND-01':
                assert page.locator('.wordmark').count()==3; assert all('northline'==x for x in page.locator('.wordmark').all_text_contents()); assert 'Not a cleared trademark' in page.locator('main').inner_text()
            elif id=='UI-TYPE-01':
                sizes=page.evaluate("['h1','h2','p'].map(s=>parseFloat(getComputedStyle(document.querySelector(s)).fontSize))"); assert sizes[0]>sizes[1]>sizes[2]; page.get_by_role('link',name='Read the type notes').click(); assert page.url.endswith('#note')
            elif id=='UI-COLOR-01':
                page.locator('#apply').click(); assert page.locator('#feedback').inner_text()=='Local change applied'; assert page.locator('.error').is_visible()
            elif id=='UI-NAV-04':
                for name,dest in [('Work','work'),('Guide','guide'),('Contact','contact')]: page.get_by_role('link',name=name,exact=True).click(); assert page.url.endswith('#'+dest)
            elif id=='UI-FLOW-01':
                page.get_by_role('link',name='Compare grades').click(); assert page.url.endswith('#grades'); page.get_by_role('link',name='How grades differ').click(); assert page.url.endswith('#detail')
            elif id=='UI-FLOW-02':
                page.get_by_role('radio',name='Sketching').check(); page.locator('button').click(); assert 'Sketch format' in page.locator('#recommend').inner_text()
            elif id=='UI-MOTION-03':
                page.emulate_media(reduced_motion='no-preference'); b=page.locator('#reveal'); b.click(); assert page.locator('#detail').is_visible(); assert page.locator('#detail').evaluate("e=>getComputedStyle(e).animationName==='appear'"); page.wait_for_function("document.querySelector('#detail').getAnimations().every(a=>a.playState==='finished')"); assert page.locator('#detail').evaluate("e=>getComputedStyle(e).opacity==='1'"); b.click(); assert not page.locator('#detail').is_visible(); b.click(); b.click(); assert not page.locator('#detail').is_visible(); page.emulate_media(reduced_motion='reduce'); b.click(); assert page.locator('#detail').is_visible(); assert page.locator('#detail').evaluate("e=>getComputedStyle(e).animationName==='none'")
            elif id=='UI-FLOW-03':
                page.get_by_role('link',name='Continue to the example').click(); assert page.url.endswith('#next')
            else: raise AssertionError(f'Missing explicit smoke assertion for {id}')
            assert not errors,(id,errors)
            page.close();passed.append(id); print('PASS',id)
        browser.close()
    print(f'{len(passed)} preview smoke checks passed ({engine}).')
if __name__=='__main__':run()
