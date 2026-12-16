import re,subprocess,html,time,sys,json
KW=re.compile(r'(\d+\s*[-–]\s*\d+\s*(năm|years?)|\d+\+?\s*(năm|years?)|tuổi|age|triệu|tr/|VND|USD|\$|million|Trung|Chinese|Korean|Hàn|Japanese|Nhật|Capital Place|Tower|Tòa|Building|Floor|Tầng|fresher|graduate|hạn|deadline)',re.I)
for i in sys.argv[1:]:
  t=''
  for a in range(3):
    t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0","https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/"+i],capture_output=True,text=True).stdout
    if len(t)>500: break
    time.sleep(3)
  ti=re.search(r'topcard__title">(.*?)<',t); co=re.search(r'topcard__org-name-link[^>]*>\s*(.*?)\s*<',t,re.S)
  po=re.search(r'posted-time-ago__text[^>]*>\s*(.*?)\s*<',t,re.S)
  sen=re.findall(r'criteria__text">\s*(.*?)\s*<',t,re.S)
  sal=re.search(r'salary[^>]*>\s*(.*?)\s*<',t,re.S)
  d=re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>',t,re.S)
  d=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',d.group(1)))) if d else ''
  open('li_%s.txt'%i,'w').write(d)
  closed='closed' if 'No longer accepting' in t else ''
  print('==',i,html.unescape(ti.group(1)) if ti else 'NA','|',html.unescape(co.group(1)) if co else '','|',po.group(1) if po else '','|',sen[:2],closed,len(d))
  hits=[]
  for m in KW.finditer(d):
    hits.append(d[max(0,m.start()-50):m.end()+40])
    if len(hits)>=7: break
  for h in hits: print('   ',h)
  time.sleep(0.8)
