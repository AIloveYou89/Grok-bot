import re,sys,html
for f in sys.argv[1:]:
    s=open(f).read()
    t=re.search(r'top-card-layout__title[^>]*>(.*?)<',s,re.S)
    c=re.search(r'topcard__org-name-link[^>]*>\s*(.*?)\s*<',s,re.S)
    d=re.search(r'posted-time-ago__text[^>]*>\s*(.*?)\s*<',s,re.S)
    closed='closed' if 'No longer accepting' in s else ''
    b=re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>',s,re.S)
    body=re.sub(r'<[^>]+>',' ',b.group(1)) if b else 'NOBODY'
    body=re.sub(r'\s+',' ',html.unescape(body))
    print('=====',f,'|',t and html.unescape(t.group(1).strip()),'|',c and html.unescape(c.group(1)),'|',d and d.group(1),closed)
    print(body[:2500])
