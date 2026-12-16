import re,glob,html,json
seen={}
for f in sorted(glob.glob('li*_*.html')):
    s=open(f).read()
    for card in s.split('<li>')[1:]:
        m=re.search(r'jobs/view/[^"]*?-(\d{8,})',card) or re.search(r'jobPosting:(\d+)',card)
        if not m: continue
        jid=m.group(1)
        t=re.search(r'base-search-card__title">\s*(.*?)\s*</h3>',card,re.S)
        c=re.search(r'base-search-card__subtitle">.*?>\s*(.*?)\s*</a>',card,re.S) or re.search(r'base-search-card__subtitle">\s*(.*?)\s*</h4>',card,re.S)
        l=re.search(r'job-search-card__location">\s*(.*?)\s*</span>',card,re.S)
        d=re.search(r'datetime="([^"]+)"',card)
        if jid not in seen:
            seen[jid]=(html.unescape(t.group(1)) if t else '',html.unescape(c.group(1)) if c else '',l.group(1) if l else '',d.group(1) if d else '')
sent=open('../da-gui.md').read()
for jid,(t,c,l,d) in sorted(seen.items(),key=lambda x:x[1][3],reverse=True):
    flag='SENT' if jid in sent else ''
    print(jid,d,flag,'|',c,'|',t,'|',l)
