import json,subprocess
Q=["sales manager","sales executive","trưởng phòng kinh doanh","nhân viên kinh doanh","business development","key account","account manager","thương mại điện tử","e-commerce","shopee","tiktok shop","AI automation","AI agent","trưởng nhóm kinh doanh","giám đốc kinh doanh","kinh doanh","sales","bán hàng B2B"]
out={}
for q in Q:
  for p in range(3):
    body=dict(userId=0,query=q,filter=[{"field":"workingLocations.cityId","value":"24"}],ranges=[],order=[{"field":"approvedOn","value":"desc"}],hitsPerPage=50,page=p,retrieveFields=["jobId","jobTitle","companyName","approvedOn","expiredOn","salaryMin","salaryMax","prettySalary","jobUrl","address","jobLevelVI","isSalaryVisible","workingLocations"])
    r=subprocess.run(["curl","-s","-m","30","-X","POST","https://ms.vietnamworks.com/job-search/v1.0/search","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
    try: d=json.loads(r)["data"]
    except Exception as e: print('err',q,r[:200]); break
    stop=False
    for j in d:
      if j["approvedOn"]<"2026-12-10": stop=True; continue
      out[j["jobId"]]=dict(t=j["jobTitle"],c=j["companyName"],a=j["approvedOn"][:16],e=j["expiredOn"][:10],s=j.get("prettySalary"),u=j["jobUrl"],ad=(j.get("address") or "")[:80],lv=j.get("jobLevelVI"),q=q)
    if stop or len(d)<50: break
json.dump(out,open('vnw.json','w'),ensure_ascii=False,indent=0)
print(len(out))
