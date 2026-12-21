import os,json,re
from playwright.sync_api import sync_playwright
B='http://localhost:5180'; out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'allshots'); os.makedirs(out,exist_ok=True)
fails=[]; n=0
def ok(name,c,d=''):
    global n; n+=1
    if not c: fails.append((name,d)); print('FAIL',name,d)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    idx=pg.goto(B+'/blog'); slugs=pg.evaluate('[...document.querySelectorAll(".sl-postlist a")].map(a=>a.getAttribute("href").split("/").pop())')
    ok('index lists 12',len(slugs)==12,str(len(slugs)))
    sm=pg.goto(B+'/sitemap.xml').text(); ok('sitemap 12',sm.count('/blog/')==12,str(sm.count('/blog/')))
    pg.close()
    for slug in slugs:
        for name,vw,vh in [('1280',1280,900),('768',768,1024),('375',375,812)]:
            pg=b.new_page(viewport={'width':vw,'height':vh}); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            r=pg.goto(f'{B}/blog/{slug}',wait_until='networkidle')
            ok(f'{slug} {name} 200',r.status==200,str(r.status))
            for y in range(0,pg.evaluate('document.body.scrollHeight'),600): pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(40)
            pg.wait_for_timeout(600)
            ok(f'{slug} {name} overflow',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),str(pg.evaluate('document.documentElement.scrollWidth')))
            bad=pg.evaluate('[...document.querySelectorAll(".sl-post img, .sl-related img")].filter(i=>!i.complete||i.naturalWidth==0).map(i=>i.currentSrc||i.src)')
            ok(f'{slug} {name} images',not bad,str(bad[:3]))
            ok(f'{slug} {name} js',not errs,str(errs[:1]))
            if name=='1280':
                body=pg.inner_text('main')
                ok(f'{slug} dashes','\u2014' not in body and '\u2013' not in body)
                ok(f'{slug} TED',not re.search(r'\bTED',body))
                ok(f'{slug} literal md',not re.search(r'\*\*|\]\(|&gt;|^#',body,re.M),re.findall(r'.{20}(?:\*\*|\]\(|&gt;).{20}',body)[:2])
                ok(f'{slug} one h1',pg.locator('h1').count()==1)
                lds=[json.loads(x).get('@type') for x in pg.locator('script[type="application/ld+json"]').all_inner_texts()]
                ok(f'{slug} jsonld','BlogPosting' in lds and 'FAQPage' in lds,str(lds))
                broken=pg.evaluate('[...document.querySelectorAll(".sl-post__body a[href^=\'/\']")].map(a=>a.getAttribute("href"))')
                for h in set(broken):
                    rr=pg.request.get(B+h); ok(f'{slug} link {h}',rr.status==200,str(rr.status))
                pg.screenshot(path=f'{out}/{slug}-1280.png',full_page=True)
            if name=='375': pg.screenshot(path=f'{out}/{slug}-375.png',full_page=True)
            pg.close()
    b.close()
print(n-len(fails),'/',n)
