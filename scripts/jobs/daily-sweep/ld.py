import re,sys,subprocess,html,json
KW=re.compile(r'(\d+\s*[-–]\s*\d+\s*tuổi|tuổi[^.]{0,30}|tiếng (Trung|Hàn|Nhật)|Chinese|Korean|Japanese|Mandarin|tiếng Anh[^.]{0,30}|English[^.]{0,30}|Tòa[^.,]{0,40}|Tower[^.,]{0,30}|Building[^.,]{0,30}|Tầng[^.,]{0,40}|\d+\s*[-–]\s*\d+\s*năm|\d\+? năm kinh nghiệm)',re.I)
for u in sys.argv[1:]:
    t=subprocess.run(["curl","--compressed","-sL","-m","25","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    found=0
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',t,re.S):
        try: d=json.loads(m.group(1),strict=False)
        except Exception as e: continue
        for x in (d if isinstance(d,list) else d.get('@graph',[d])):
          if isinstance(x,dict) and x.get('@type')=='JobPosting':
            found=1
            desc=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',html.unescape(x.get('description','')))))
            org=x.get('hiringOrganization') or {}
            loc=x.get('jobLocation'); loc=loc[0] if isinstance(loc,list) and loc else loc
            ad=(loc or {}).get('address',{}) if isinstance(loc,dict) else {}
            bs=x.get('baseSalary',{}); v=bs.get('value',{}) if isinstance(bs,dict) else {}
            print('==',x.get('title'),'|',org.get('name') if isinstance(org,dict) else org,'|',x.get('datePosted'),'->',x.get('validThrough'),'|',v.get('minValue'),v.get('maxValue'),v.get('value'),'|',(ad.get('streetAddress') if isinstance(ad,dict) else ad),ad.get('addressRegion') if isinstance(ad,dict) else '','|',u)
            hs=list(dict.fromkeys(mm.group(0) for mm in KW.finditer(desc)))[:8]
            print('   ',' ;; '.join(hs))
    if not found: print('!! no ld',len(t),u)
