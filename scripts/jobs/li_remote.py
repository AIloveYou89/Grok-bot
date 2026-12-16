import re,urllib.parse,subprocess,html,time,sys
seen={}
for q in sys.argv[1:]:
  for start in (0,25):
    u="https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=%s&location=Vietnam&f_WT=2&f_TPR=r2592000&start=%d"%(urllib.parse.quote(q),start)
    t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    for c in t.split("<li>")[1:]:
      m=re.search(r'jobPosting:(\d+)',c)
      if not m: continue
      i=m.group(1)
      if i in seen: continue
      ti=re.search(r'base-search-card__title">\s*(.*?)\s*</h3>',c,re.S); co=re.search(r'base-search-card__subtitle">.*?>\s*(.*?)\s*</a>',c,re.S)
      dt=re.search(r'datetime="([\d-]+)"',c)
      seen[i]=1
      co2=html.unescape(co.group(1)) if co else ''
      if '<' in co2: co2='(ẩn)'
      print(i,dt.group(1) if dt else '',html.unescape(ti.group(1))[:75] if ti else '','|',co2[:35],'|',q,flush=True)
    time.sleep(3)
