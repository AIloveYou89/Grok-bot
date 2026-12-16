import re,sys,subprocess,html,json
for u in sys.argv[1:]:
    t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    print("=====",u,len(t))
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',t,re.S):
        try: d=json.loads(m.group(1))
        except: continue
        if isinstance(d,dict) and d.get('@type')=='JobPosting':
            desc=re.sub(r'<[^>]+>','\n',html.unescape(d.get('description','')))
            desc=re.sub(r'\n\s*\n+','\n',desc)
            print(d.get('title'),'|',d.get('datePosted'),'|',d.get('validThrough'))
            print(json.dumps(d.get('baseSalary'),ensure_ascii=False)[:200])
            print(json.dumps(d.get('hiringOrganization'),ensure_ascii=False)[:300])
            print(json.dumps(d.get('jobLocation'),ensure_ascii=False)[:300])
            print(desc[:1800])
