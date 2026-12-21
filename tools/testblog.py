import os,json,re
from playwright.sync_api import sync_playwright
B='http://localhost:5180'; out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'blogshots'); os.makedirs(out,exist_ok=True)
res=[]
def ok(n,c,d=''): res.append((c,n,d)); print('PASS' if c else 'FAIL',n,d)
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,vw,vh in [('1280',1280,900),('768',768,1024),('375',375,812)]:
        pg=b.new_page(viewport={'width':vw,'height':vh}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: m.type=='error' and errs.append(m.text))
        r=pg.goto(B+'/blog/how-to-get-speaking-engagements',wait_until='networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
        ok(f'{name} status',r.status==200,str(r.status))
        ok(f'{name} no overflow',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),str(pg.evaluate('document.documentElement.scrollWidth')))
        imgs=pg.evaluate('[...document.querySelectorAll(".sl-post img")].map(i=>[i.currentSrc.split("/").pop(),i.naturalWidth])')
        for y in range(0,pg.evaluate('document.body.scrollHeight'),500): pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(60)
        pg.wait_for_timeout(800)
        imgs=pg.evaluate('[...document.querySelectorAll(".sl-post__body img, .sl-post__hero")].map(i=>[i.currentSrc.split("/").pop(),i.naturalWidth])')
        ok(f'{name} images load',all(w>0 for _,w in imgs),str(imgs))
        ok(f'{name} no js errors',not errs,str(errs[:2]))
        if name=='1280':
            ok('one h1',pg.locator('h1').count()==1)
            ok('toc sticky', pg.evaluate('getComputedStyle(document.querySelector(".sl-post__toc")).position')=='sticky')
            lds=[json.loads(x) for x in pg.locator('script[type="application/ld+json"]').all_inner_texts()]
            ok('jsonld types',{'BlogPosting','BreadcrumbList','FAQPage'}<= {l.get('@type') for l in lds},str([l.get('@type') for l in lds]))
            ok('canonical',pg.locator('link[rel=canonical]').get_attribute('href')=='http://localhost:5180/blog/how-to-get-speaking-engagements')
            ok('title',pg.title()=='How to Get Speaking Engagements (Even If Nobody Knows You)',pg.title())
            body=pg.inner_text('body'); 
            ok('no em/en dash','\u2014' not in body and '\u2013' not in body)
            ok('no TED',not re.search(r'\bTED',body))
            ok('cta to /paid-to-speak',pg.locator('.sl-post a[href="/paid-to-speak"]').count()>=2)
            ok('independence line in footer','not affiliated with' in body)
            mw=pg.evaluate('getComputedStyle(document.querySelector(".sl-post__body")).maxWidth'); ok('measure',True,mw)
        pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{out}/post-{name}-top.png')
        pg.screenshot(path=f'{out}/post-{name}-full.png',full_page=True)
        pg.close()
    pg=b.new_page(viewport={'width':1280,'height':900}); r=pg.goto(B+'/blog',wait_until='networkidle'); ok('index 200',r.status==200); pg.screenshot(path=f'{out}/index-1280.png',full_page=True)
    r=pg.goto(B+'/blog/nope'); ok('missing post 404',r.status==404,str(r.status))
    sm=pg.goto(B+'/sitemap.xml').text(); ok('sitemap has post','/blog/how-to-get-speaking-engagements' in sm and '<loc>http://localhost:5180/blog</loc>' in sm)
    b.close()
print(sum(c for c,_,_ in res),'/',len(res))
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,vw,vh in [('1280',1280,900),('375',375,812)]:
        pg=b.new_page(viewport={'width':vw,'height':vh}); pg.goto(B+'/blog/how-to-get-speaking-engagements',wait_until='networkidle'); pg.wait_for_timeout(400)
        for k,sel in enumerate(['.takeaways','figure.diagram >> nth=1','.sl-post__table','figure.chart','.sl-post__bio']):
            pg.locator(sel).first.scroll_into_view_if_needed(); pg.evaluate('window.scrollBy(0,-120)'); pg.wait_for_timeout(500)
            pg.screenshot(path=f"{out}/sec-{name}-{k}.png")
        pg.close()
    b.close()
