import re,sys,subprocess,html,time
for i in sys.argv[1:]:
    time.sleep(2)
    for k in range(3):
        t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0","https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/"+i],capture_output=True,text=True).stdout
        if 'markup' in t: break
        time.sleep(4)
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    m=re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>',t,re.S)
    body=m.group(1) if m else ''
    ti=re.search(r'topcard__title[^>]*>(.*?)</h',t,re.S)
    body=re.sub(r'<(br|li|/p|/li|/h\d|/ul)[^>]*>','\n',body)
    body=html.unescape(re.sub(r'<[^>]+>',' ',body))
    body=re.sub(r'[ \t]+',' ',body); body=re.sub(r'\n\s*\n+','\n',body)
    open("d_%s.txt"%i,"w").write(body)
    print("=====",i,ti.group(1).strip() if ti else '',len(body))
    for l in body.split('\n'):
        if re.search(r'lương|thu nhập|triệu|tr\b|VND|VNĐ|USD|salary|\$|tuổi|giới tính|nữ|nam|tiếng trung|chinese|mandarin|HSK|Hà Nội|Hanoi|địa điểm|năm kinh nghiệm|years',l,re.I): print('  ',l.strip()[:220])
