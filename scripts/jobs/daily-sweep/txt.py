import re,html,subprocess,sys
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"
for u in sys.argv[1:]:
  t=subprocess.run(["curl","--compressed","-sL","-m","30","-A",UA,u],capture_output=True,text=True).stdout
  t=re.sub(r'<script.*?</script>|<style.*?</style>|<svg.*?</svg>','',t,flags=re.S)
  x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
  i=max(x.find('Mô tả'),0)
  print('=====',u[-60:]); print(x[i:i+2200]); print()
