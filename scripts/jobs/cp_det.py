import re,subprocess,html,time,sys
for i in sys.argv[1:]:
    for a in range(3):
        t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0","https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/"+i],capture_output=True,text=True).stdout
        if len(t)>500: break
        time.sleep(3)
    ti=re.search(r'topcard__title">(.*?)<',t); co=re.search(r'topcard__org-name-link[^>]*>\s*(.*?)\s*<',t,re.S)
    lo=re.search(r'topcard__flavor topcard__flavor--bullet">\s*(.*?)\s*<',t,re.S)
    d=re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>',t,re.S)
    d=html.unescape(re.sub(r'<[^>]+>',' ',d.group(1))) if d else ''
    d=re.sub(r'\s+',' ',d)
    hit=[m.start() for m in re.finditer(r'Capital Place|Liễu Giai|Lieu Giai|Liêu Giai',d,re.I)]
    sen=re.findall(r'criteria__text">\s*(.*?)\s*<',t,re.S)
    print('==',i,html.unescape(ti.group(1)) if ti else '',"|",html.unescape(co.group(1)) if co else '',"|",lo.group(1) if lo else '',"|",sen[:2],len(d))
    for h in hit[:2]: print('   LOC:',d[max(0,h-80):h+80])
    open('d_cp_%s.txt'%i,'w').write(d)
