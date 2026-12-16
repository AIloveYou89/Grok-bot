import re,urllib.parse,subprocess,html,time,json
KWS=["sales manager","sales executive","trưởng phòng kinh doanh","nhân viên kinh doanh","business development","key account","account manager","e-commerce","thương mại điện tử","shopee","tiktok shop","AI automation","AI agent","sales","kinh doanh","trưởng nhóm kinh doanh","ecommerce manager","marketplace","B2B sales","giám đốc kinh doanh"]
seen={}
for q in KWS:
  for tpr in ("r86400","r345600"):
    for S in (0,25,50):
      u="https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=%s&location=Hanoi&f_TPR=%s&start=%d"%(urllib.parse.quote(q),tpr,S)
      t=""
      for a in range(3):
        t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
        if t.strip() or a==2: break
        time.sleep(3)
      cards=t.split("<li>")[1:]
      for c in cards:
        m=re.search(r'jobPosting:(\d+)',c)
        if not m: continue
        i=m.group(1)
        ti=re.search(r'base-search-card__title">\s*(.*?)\s*</h3>',c,re.S)
        co=re.search(r'base-search-card__subtitle">.*?>\s*(.*?)\s*</a>',c,re.S)
        lo=re.search(r'job-search-card__location">\s*(.*?)\s*<',c,re.S)
        dt=re.search(r'datetime="(.*?)"',c)
        if i not in seen: seen[i]=dict(id=i,t=html.unescape(ti.group(1)) if ti else '',c=html.unescape(co.group(1)) if co else '',l=lo.group(1) if lo else '',d=dt.group(1) if dt else '',q=q,tpr=tpr)
      if len(cards)<10: break
      time.sleep(1)
json.dump(seen,open('li.json','w'),ensure_ascii=False,indent=0)
print(len(seen))
