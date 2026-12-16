import re,sys,html
pat=re.compile(r'(lương|thu nhập|salary|triệu|tr/|VND|USD|\$|năm kinh nghiệm|years?|tuổi|age|tiếng (Trung|Hàn|Nhật|Anh)|Chinese|Korean|Japanese|English|địa chỉ|địa điểm|tòa|tầng|Building|Tower|hạn nộp|deadline)',re.I)
for f in sys.argv[1:]:
    s=open(f).read()
    t=re.search(r'top-card-layout__title[^>]*>(.*?)<',s,re.S)
    c=re.search(r'topcard__org-name-link[^>]*>\s*(.*?)\s*<',s,re.S)
    d=re.search(r'posted-time-ago__text[^>]*>\s*(.*?)\s*<',s,re.S)
    closed='CLOSED' if 'No longer accepting' in s else ''
    b=re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>',s,re.S)
    body=re.sub(r'<[^>]+>',' ',b.group(1)) if b else 'NOBODY'
    body=re.sub(r'\s+',' ',html.unescape(body))
    print('=====',f,'|',t and html.unescape(t.group(1).strip()),'|',c and html.unescape(c.group(1)),'|',d and d.group(1),closed)
    snips=[]
    for m in pat.finditer(body):
        snips.append(body[max(0,m.start()-70):m.end()+70])
    out=' || '.join(snips)
    print(out[:900])
