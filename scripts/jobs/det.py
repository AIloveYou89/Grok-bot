import re,sys,subprocess,html
import time
for i in sys.argv[1:]:
    time.sleep(1.5)
    t=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0","https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/"+i],capture_output=True,text=True).stdout
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    m=re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>',t,re.S)
    body=m.group(1) if m else ''
    ti=re.search(r'topcard__title[^>]*>(.*?)</h',t,re.S)
    body=re.sub(r'<(br|li|/p|/li|/h\d|/ul)[^>]*>','\n',body)
    body=html.unescape(re.sub(r'<[^>]+>',' ',body))
    body=re.sub(r'[ \t]+',' ',body); body=re.sub(r'\n\s*\n+','\n',body)
    print("=====",i,ti.group(1).strip() if ti else '', len(body)); print(body[:int(2200)])
