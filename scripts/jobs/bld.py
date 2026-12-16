import re,urllib.parse,subprocess,html,time,sys
KW=re.compile(r'sale|kinh doanh|business development|account|bán hàng|BD\b|relationship|leasing|thuê|tư vấn',re.I)
BLD=re.compile(r'Lotte Center|Landmark ?72|Keangnam|Hanoi Tower|Tháp Hà Nội|Pacific Place|Techcombank Tower|TNR Tower|Discovery Complex|Tháp BIDV|BIDV Tower|Corner ?Stone|Capital Tower|Leadvisors|Sky ?City|Sun Red River|Vincom Center|Thaiholdings|Thai Holdings|Hà Nội Tower|VIT Tower|Charmvit|Mipec Tower|Lotte Mall|Grand Plaza|Ocean Park|Eurowindow|Vietinbank Tower|Prudential Tower|Peakview|Handi ?Resco|Sudico|Ford Thang Long|Thang Long Tower|VP Bank Tower|MB Grand|Vinhomes Metropolis|Vincom Metropolis|Indochina Plaza|IPH|Daeha|Hà Nội Center|Hanoi Center|Diamond Flower|Flc Twin|FLC Twin|HH4|Pacific Place|Tòa nhà Lotte|Hạng A|hạng A|Grade A|Tower|Tòa nhà|Tầng \d+|\d+(st|nd|rd|th) Floor|Floor',re.I)
seen={}
for q,S in [(a,s) for a in sys.argv[1:] for s in (0,25,50,75)]:
  u="https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=%s&location=Hanoi&f_TPR=r2592000&start=%d"%(urllib.parse.quote(q),S)
  t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
  for c in t.split("<li>")[1:]:
    m=re.search(r'jobPosting:(\d+)',c)
    if not m or m.group(1) in seen: continue
    i=m.group(1)
    ti=re.search(r'base-search-card__title">\s*(.*?)\s*</h3>',c,re.S); title=html.unescape(ti.group(1)) if ti else ''
    co=re.search(r'base-search-card__subtitle">.*?>\s*(.*?)\s*</a>',c,re.S); co=html.unescape(co.group(1))[:30] if co else ''
    seen[i]=(title,co,q)
  time.sleep(1)
print(len(seen),'candidates')
for i,(ti,co,q) in seen.items():
  if not KW.search(ti): continue
  for a in range(2):
    d=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0","https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/"+i],capture_output=True,text=True).stdout
    if len(d)>500: break
    time.sleep(3)
  m=re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>',d,re.S)
  txt=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',m.group(1)))) if m else ''
  h=BLD.search(txt)
  if h: print('HIT',i,ti,'|',co,'|',h.group(0),'|',txt[max(0,h.start()-60):h.start()+60])
  time.sleep(0.7)
