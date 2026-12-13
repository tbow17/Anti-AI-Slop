#!/usr/bin/env python3
"""Optional local Chromium UI diagnostics. Signals only, not a slop detector or release gate."""
import argparse, json, os, sys
from pathlib import Path

MEASURE = r'''() => {
 const visible=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>0&&r.height>0&&s.display!=='none'&&s.visibility!=='hidden'&&Number(s.opacity)>0&& !e.closest('[hidden]')};
 const elements=[...document.querySelectorAll('body *')].filter(visible);
 const words=t=>t.trim().split(/\s+/).filter(Boolean).length;
 let first=0,total=0;const tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
 const types=new Set(),colors=new Set();
 while(n=tw.nextNode()) {const e=n.parentElement;if(!e||e.closest('script,style,noscript,template')||!visible(e)||!n.textContent.trim())continue;const range=document.createRange();range.selectNodeContents(n);const rects=[...range.getClientRects()];if(!rects.some(r=>r.width>0&&r.height>0))continue;const c=getComputedStyle(e);total+=words(n.textContent);if(rects.some(r=>r.bottom>0&&r.top<innerHeight&&r.left<innerWidth&&r.right>0))first+=words(n.textContent);types.add(c.fontFamily+' | '+c.fontSize+' | '+c.fontWeight+' | '+c.lineHeight);colors.add(c.color);}
 const links=[...document.querySelectorAll('a[href^="#"]')].filter(visible);const broken=links.filter(a=>{const href=a.getAttribute('href');if(href==='#')return false;try{return !document.getElementById(decodeURIComponent(href.slice(1)))&&!document.getElementsByName(decodeURIComponent(href.slice(1))).length}catch{return true}}).map(a=>({label:a.innerText.trim(),target:a.getAttribute('href')}));
 const buttons=[...document.querySelectorAll('button, [role="button"]')].filter(visible).map(e=>{let s=getComputedStyle(e),r=e.getBoundingClientRect(),range=document.createRange();range.selectNodeContents(e);let q=range.getBoundingClientRect();return {label:(e.innerText||e.getAttribute('aria-label')||'').trim(),width:Math.round(r.width),height:Math.round(r.height),textAlign:s.textAlign,alignItems:s.alignItems,justifyContent:s.justifyContent,labelMidpointOffsetPx:!e.querySelector('svg,img')&&q.width?Math.round(q.left+q.width/2-r.left-r.width/2):null,disabled:e.matches(':disabled,[aria-disabled=true]')}});
 const images=[...document.images].filter(visible).filter(i=>i.complete&&!i.naturalWidth).map(i=>i.getAttribute('src'));
 return {viewport:[innerWidth,innerHeight],firstViewportTextWordsApprox:first,totalTextWordsApprox:total,headings:elements.filter(e=>/^H[1-6]$/.test(e.tagName)).map(e=>({level:e.tagName,text:e.innerText.trim().slice(0,160)})),textStyleCount:types.size,textStyles:[...types].slice(0,30),textColors:[...colors].slice(0,30),documentOverflowPx:Math.max(0,document.documentElement.scrollWidth-innerWidth),brokenSamePageTargets:broken,brokenVisibleImages:images,buttons:buttons.slice(0,100),buttonCount:buttons.length,animationDeclarations:elements.filter(e=>getComputedStyle(e).animationName!=='none').length,transitionDeclarations:elements.filter(e=>getComputedStyle(e).transitionDuration.split(',').some(d=>parseFloat(d)>0)).length};
}'''

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('html',type=Path);p.add_argument('--output',type=Path);p.add_argument('--screenshot-dir',type=Path);a=p.parse_args()
 target=a.html.resolve()
 if not target.is_file() or target.suffix.lower() not in ('.html','.htm'):p.error('Supply an existing, trusted local HTML file.')
 try:from playwright.sync_api import sync_playwright
 except ImportError:print('Playwright is not installed. Use the manual rendered review; no dependency installed.',file=sys.stderr);return 2
 result={'source':target.name,'scope':'Trusted local HTML loaded as standalone content; HTTP(S) blocked. Relative linked assets and navigation are not verified in this mode. Static browser observations, not actual interaction or aesthetic assessment. Text counts include partially visible text nodes and may include accessible helper text. Styles/colours are samples; alignment offset is a signal, not a fail. CSS motion declarations do not prove playback.','measurements':[]}
 if a.screenshot_dir:a.screenshot_dir.mkdir(parents=True,exist_ok=True)
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'] if os.getenv('CHROMIUM_NO_SANDBOX')=='1' else [])
  result['browser']=browser.version
  for width in (390,768,1440):
   for motion in ('no-preference','reduce'):
    page=browser.new_page(viewport={'width':width,'height':800},reduced_motion=motion)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('http**',lambda r:r.abort())
    page.set_content(target.read_text(encoding='utf-8'),wait_until='load',timeout=15000);page.evaluate('document.fonts.ready');d=page.evaluate(MEASURE);d.update(motion=motion,pageErrors=errors);result['measurements'].append(d)
    if a.screenshot_dir and motion=='no-preference':page.screenshot(path=str(a.screenshot_dir/f'{width}.png'),full_page=True,animations='disabled')
    page.close()
  browser.close()
 s=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
 if a.output:a.output.write_text(s,encoding='utf-8')
 else:print(s,end='')
 return 0
if __name__=='__main__':sys.exit(main())
