import subprocess,re,html,sys
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"
KW=re.compile(r'(Hạn nộp[^|]{0,30}|Ngày đăng[^|]{0,25}|Đăng (ngày|lúc)?[^|]{0,20}|Hết hạn[^|]{0,25}|datePosted"?:?\s*"?[0-9T:\-+]{8,25}|validThrough"?:?\s*"?[0-9T:\-+]{8,25}|Mức lương[^|]{0,40}|Lương[: ][^|]{0,30}|tuổi[^|]{0,25}|năm kinh nghiệm|Kinh nghiệm[^|]{0,30}|Tầng[^|]{0,60}|Tòa nhà[^|]{0,50}|tiếng (Trung|Hàn|Nhật)|Công ty[^|]{0,60})',re.I)
for u in sys.argv[1:]:
  t=subprocess.run(["curl","--compressed","-s","-L","-m","30","-A",UA,"-w","\n%{http_code}",u],capture_output=True,text=True).stdout
  code=t.strip().split('\n')[-1]
  ld=re.findall(r'"(datePosted|validThrough|name|baseSalary|minValue|maxValue|streetAddress)"\s*:\s*"?([^",}]{1,90})',t)
  txt=re.sub(r'\s+',' ',html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)))
  txt=re.sub(r'<[^>]+>','|',txt)
  ti=re.search(r'<title>(.*?)</title>',t,re.S)
  print('==',code,u[-70:],'|',html.unescape(ti.group(1)).strip()[:100] if ti else '')
  print('   LD:',[x for x in ld if x[0]!='name'][:10], [x[1] for x in ld if x[0]=='name'][:4])
  seen=set();n=0
  for m in KW.finditer(txt):
    s=m.group(0).strip()[:70]
    if s in seen: continue
    seen.add(s); n+=1; print('   ',s)
    if n>=12: break
