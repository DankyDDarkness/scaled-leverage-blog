import sys,re,os
BAN=['\u2014','\u2013','TED','free','Free','agency','Agency','guarantee','delve','leverage ','leveraging','Moreover','Furthermore','landscape','unlock','game-chang','seamless','robust','crucial','pivotal','showcase','tapestry','vibrant','navigate','elevate','empower','journey','realm','embark','foster','It\'s worth noting','cutting-edge']
for p in sys.argv[2:]:
    s=open(p,encoding='utf8').read(); fm,body=s.split('---',2)[1:]
    slug=re.search(r'slug: (.*)',fm).group(1).strip()
    t=re.search(r'seo_title: (.*)',fm).group(1); m=re.search(r'meta_description: (.*)',fm).group(1)
    txt=re.sub(r'<[^>]+>|\(http[^)]+\)|\(/[^)]+\)','',body)
    print(f'== {slug}: {len(re.findall(r"[A-Za-z]+",txt))} words, title {len(t)}, meta {len(m)}')
    for b in BAN:
        for mm in re.finditer(re.escape(b),body): print('  BAN',repr(b),'|',body[max(0,mm.start()-50):mm.start()+40].replace('\n',' '))
    for mm in re.finditer(r"(?:isn't|is not|not just|not only)[^.]{0,60}[.,;] (?:it's|It's|but|It is)",body): print('  NEGPAR |',mm.group(0)[:100])
    for src in re.findall(r'(?:src|srcset)="/blog-assets/([^"]+)"',body):
        if not os.path.exists(os.path.join(sys.argv[1],'assets',src)): print('  MISSING',src)
    for q,a in re.findall(r'### (.*)\n((?:.+\n?)+?)(?=\n|$)',body.split('## Questions people ask')[-1]): 
        n=len(a.split()); 
        if not 40<=n<=80: print('  FAQ len',n,q)
    links=re.findall(r'\]\((/[^)]*)\)',body); out=re.findall(r'\]\((http[^)]*)\)',body)
    print('  internal',len(links),sorted(set(links)),'outbound',len(out))
