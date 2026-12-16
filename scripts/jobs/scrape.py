import re,sys,urllib.parse,subprocess,html,json
qs=["sales manager","trưởng phòng kinh doanh","trưởng nhóm kinh doanh","B2B sales manager","head of sales","ecommerce manager","thương mại điện tử","Shopee","TikTok Shop","Lazada","marketplace manager","AI automation","AI agent","AI engineer","automation specialist","business development manager","key account manager","giám đốc kinh doanh"]
seen={}
for q in qs:
  for start in (0,25):
    u="https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=%s&location=Hanoi&f_TPR=r604800&start=%d"%(urllib.parse.quote(q),start)
    t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    for c in t.split("<li>")[1:]:
      m=re.search(r'jobPosting:(\d+)',c)
      if not m: continue
      i=m.group(1)
      title=re.search(r'base-search-card__title">\s*(.*?)\s*</h3>',c,re.S)
      comp=re.search(r'base-search-card__subtitle">.*?>\s*(.*?)\s*</a>',c,re.S)
      loc=re.search(r'job-search-card__location">\s*(.*?)\s*</span>',c,re.S)
      dt=re.search(r'datetime="([\d-]+)"',c)
      seen.setdefault(i,dict(id=i,title=html.unescape(title.group(1)) if title else '',comp=html.unescape(comp.group(1)) if comp else '',loc=html.unescape(loc.group(1)) if loc else '',date=dt.group(1) if dt else '',q=q))
json.dump(list(seen.values()),open("li.json","w"),ensure_ascii=False,indent=0)
for v in seen.values(): print(v['id'],v['date'],v['title'],'|',v['comp'],'|',v['loc'])
print(len(seen))
