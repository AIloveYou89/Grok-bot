import json,subprocess,re,html,sys
KW=re.compile(r'(\d+\s*[-–]\s*\d+\s*(năm|years?)|\d+\+?\s*(năm|years?)|tuổi|age\b|tiếng (Trung|Hàn|Nhật)|Chinese|Korean|Japanese|Mandarin|tiếng Anh|English|lương|thu nhập|salary|Tower|Tòa|Building|Tầng)',re.I)
for jid in sys.argv[1:]:
  body=dict(userId=0,query="",filter=[{"field":"jobId","value":jid}],ranges=[],order=[],hitsPerPage=1,page=0,retrieveFields=["jobTitle","companyName","approvedOn","expiredOn","prettySalary","jobUrl","address","jobDescription","jobRequirement","companySize","jobLevelVI","yearsOfExperience","companyId"])
  r=subprocess.run(["curl","-s","-m","30","-X","POST","https://ms.vietnamworks.com/job-search/v1.0/search","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
  try: j=json.loads(r)["data"][0]
  except: print('ERR',jid,r[:150]); continue
  d=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',(j.get('jobDescription') or '')+' || '+(j.get('jobRequirement') or ''))))
  open('vnw_%s.txt'%jid,'w').write(json.dumps(j,ensure_ascii=False)[:300]+'\n'+d)
  print('==',jid,j['jobTitle'][:70],'|',j['companyName'][:40],'|',j['approvedOn'][:10],'->',j['expiredOn'][:10],'|',j.get('prettySalary'),'|',j.get('yearsOfExperience'),'|',(j.get('address') or '')[:70],'|',j['jobUrl'])
  hs=[d[max(0,m.start()-40):m.end()+30] for m in KW.finditer(d)][:6]
  for h in hs: print('   ',h)
